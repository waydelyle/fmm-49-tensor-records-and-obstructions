#!/usr/bin/env python3
"""
Portable Pure-Python Exact Verifier for Algebraic Obstruction Certificates
and Cyclic Pair-Trace Denominator Histograms.

Requires Python 3.10+ (uses PEP 604 union-type syntax). Zero third-party
dependencies (Python stdlib only) and zero floating-point arithmetic anywhere
in verification logic. All validation checks use explicit exceptions so they
remain fully enforced under `python3 -O`.

Verifies:
  1. AlphaTensor 4x4x4:47 (F_2) Mod-4 Hensel Lift Obstruction Certificate
     (certificates/mod4_certificate.json; mod-4 nonliftability and 2117/2118/139
     Jacobian rigidity previously established by Kauers and Moosbauer
     arXiv:2212.01175, Cloudroom 2026 Theorem 4, and Stapleton 2026):
       - Verifies SHA-256 of member 4,4,4.npy from factorizations_f2.npz.
       - Verifies all 4,096 mod-2 Brent equations.
       - Verifies the 491 unique equation indices XOR to (0, 0, 0) on all 2,256
         variables and 1 on the mod-4 Hensel RHS.
       - Independently computes exact GF(2) ranks: rank(J) = 2117,
         rank([J|b]) = 2118, nullity = 139, and verifies dim(gauge) = 139
         with every gauge generator lying inside ker(J).

  2. Cyclic Pair-Trace Denominator Histograms under GL(Qbar)^3 x (Qbar*)^(2R)
     (each term scaling triple (a_r, b_r, c_r) with a_r b_r c_r = 1 has two
     free parameters, giving a 2R-dimensional rescaling torus before quotienting
     any kernel; pairwise trace integrality barrier and 4x4x4:48 half-valued
     witness previously established by Moran, Schwartz, and Yuan
     arXiv:2602.13171 Section 3.2 & Proposition 3 and Aghilliotti 2026):
       - Checks denominator-histogram preservation under an explicit non-trivial
         (P, Q, R) in GL_4(Q)^3 and per-term rescaling a_r b_r c_r = 1 (exact
         pairwise invariance of each tr(T_r T_s) follows from the algebraic
         conjugation proof).
       - Lille 4x4x4:48 Z[1/2]: exact Brent check + 128/1128 pairs with
         tr(T_r T_s) = 1/2 on axes 0 and 1 (0 on axis 2) -> 2-adic obstruction.
       - 4x4x6:72 Q: 384/2556 pairs with reduced denominator 2 on axes 0 and 1
         (0 on axis 2) -> 2-adic obstruction.
       - 6x6x6:151 Q: 288 pairs with denominator 2, 216 with denominator 3,
         and 72 with denominator 4 (of 11,325 pairs) on all three axes ->
         simultaneous 2-adic and 3-adic obstructions.

Usage:
  python3 verification/verify_obstructions.py [--cache-dir DIR]
"""

import argparse
import ast
import bz2
from collections import Counter
from fractions import Fraction
import hashlib
import io
import json
import pathlib
import re
import struct
import sys
import urllib.request
import zipfile

UPSTREAM_SOURCES = {
    "factorizations_f2.npz": {
        "url": "https://raw.githubusercontent.com/google-deepmind/alphatensor/main/algorithms/factorizations_f2.npz",
        "sha256": "70f09f349d8d2874ef0e0e089459c7320f5aa3eef277df5ffa67f573709db2da",
    },
    "4x4x4_tensor.mpl.bz2": {
        "url": "https://fmm.univ-lille.fr/4x4x4_tensor.mpl.bz2",
        "sha256": "5e6c6488e9982961d8d476dcc09972ce7de7a74a1deb0c913fbd309679ba2c49",
    },
    "4x4x6_m72_Q.json": {
        "url": "https://raw.githubusercontent.com/compxed/fmm-4x4x6/eb74a9eac0029d9fd395c8821b28e8983b54ef50/schemes/4x4x6_m72_Q.json",
        "sha256": "8ed6bed55dc7e265f9c28c6d08f95768a302c39f3e7a034e171bf0fd1ae697ab",
    },
    "6x6x6_m151_Q.json": {
        "url": "https://raw.githubusercontent.com/compxed/fmm-4x4x6/eb74a9eac0029d9fd395c8821b28e8983b54ef50/schemes/6x6x6_m151_Q.json",
        "sha256": "f3d673b529d42c8e3033153a964a191d6967219e14ca636113482b85d8af8eee",
    },
}


def fetch_or_load(filename: str, cache_dir: pathlib.Path | None) -> bytes:
    spec = UPSTREAM_SOURCES[filename]
    if cache_dir is not None:
        local = cache_dir / filename
        if local.exists():
            raw = local.read_bytes()
            got = hashlib.sha256(raw).hexdigest()
            if got != spec["sha256"]:
                raise RuntimeError(
                    f"SHA-256 mismatch for cached {local}: got {got}, expected {spec['sha256']}"
                )
            return raw

    req = urllib.request.Request(
        spec["url"], headers={"User-Agent": "fmm-obstruction-verifier/1.0"}
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read()
    got = hashlib.sha256(raw).hexdigest()
    if got != spec["sha256"]:
        raise RuntimeError(
            f"SHA-256 mismatch for {spec['url']}: got {got}, expected {spec['sha256']}"
        )
    if cache_dir is not None:
        cache_dir.mkdir(parents=True, exist_ok=True)
        (cache_dir / filename).write_bytes(raw)
    return raw


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def gf2_rank(rows: list[int]) -> int:
    basis: dict[int, int] = {}
    for x in rows:
        while x:
            bit = x.bit_length() - 1
            if bit in basis:
                x ^= basis[bit]
            else:
                basis[bit] = x
                break
    return len(basis)


def verify_mod4_certificate(repo_root: pathlib.Path, cache_dir: pathlib.Path | None) -> None:
    print("=== 1. AlphaTensor 4x4x4:47 (F_2) Mod-4 Hensel Lift Obstruction ===")
    cert_path = repo_root / "certificates" / "mod4_certificate.json"
    cert = json.loads(cert_path.read_text())

    npz_bytes = fetch_or_load("factorizations_f2.npz", cache_dir)
    with zipfile.ZipFile(io.BytesIO(npz_bytes), "r") as zf:
        raw = zf.read("4,4,4.npy")

    sha = hashlib.sha256(raw).hexdigest()
    _require(sha == cert["member_sha256"], "member_sha256 mismatch")
    print(f"  4,4,4.npy SHA-256 match: {sha}")

    # Pure-Python .npy parser
    _require(raw[:6] == b"\x93NUMPY", "Invalid .npy magic header")
    major = raw[6]
    if major == 1:
        hlen = struct.unpack("<H", raw[8:10])[0]
        hdr_end = 10 + hlen
        hdr_bytes = raw[10:hdr_end]
    else:
        hlen = struct.unpack("<I", raw[8:12])[0]
        hdr_end = 12 + hlen
        hdr_bytes = raw[12:hdr_end]
    hdr = ast.literal_eval(hdr_bytes.decode("latin1").strip())
    shape = hdr["shape"]
    descr = hdr["descr"]
    payload = raw[hdr_end:]
    _require(shape == (3, 16, 47), f"Unexpected shape {shape}")

    if descr in ("<i4", "|i4"):
        vals = struct.unpack(f"<{len(payload) // 4}i", payload)
    elif descr in ("<i8", "|i8"):
        vals = struct.unpack(f"<{len(payload) // 8}q", payload)
    elif descr in ("|u1", "|b1", "|i1"):
        vals = list(payload)
    else:
        raise RuntimeError(f"Unsupported npy dtype: {descr}")

    R = 47

    def get_mat(k: int) -> list[list[int]]:
        out = [[0] * 16 for _ in range(R)]
        base = k * 16 * R
        for idx in range(16):
            for r in range(R):
                out[r][idx] = vals[base + idx * R + r] & 1
        return out

    U = get_mat(0)
    V = get_mat(1)
    W_raw = get_mat(2)

    target_direct = [[[0] * 16 for _ in range(16)] for _ in range(16)]
    target_trace = [[[0] * 16 for _ in range(16)] for _ in range(16)]
    for i in range(4):
        for j in range(4):
            for k in range(4):
                target_direct[i * 4 + j][j * 4 + k][i * 4 + k] = 1
                target_trace[i * 4 + j][j * 4 + k][k * 4 + i] = 1

    def eval_tensor(U_m, V_m, W_m):
        T = [[[0] * 16 for _ in range(16)] for _ in range(16)]
        for r in range(R):
            us = [a for a in range(16) if U_m[r][a]]
            vs = [b for b in range(16) if V_m[r][b]]
            ws = [c for c in range(16) if W_m[r][c]]
            for a in us:
                for b in vs:
                    row = T[a][b]
                    for c in ws:
                        row[c] += 1
        return T

    T_raw = eval_tensor(U, V, W_raw)
    dir_err = sum(
        (T_raw[a][b][c] & 1) != target_direct[a][b][c]
        for a in range(16)
        for b in range(16)
        for c in range(16)
    )
    tr_err = sum(
        (T_raw[a][b][c] & 1) != target_trace[a][b][c]
        for a in range(16)
        for b in range(16)
        for c in range(16)
    )
    if dir_err == 0 and tr_err != 0:
        W = [[W_raw[r][(c % 4) * 4 + (c // 4)] for c in range(16)] for r in range(R)]
        T = eval_tensor(U, V, W)
    else:
        _require(tr_err == 0, f"Trace-convention mod-2 error count nonzero: {tr_err}")
        W = W_raw
        T = T_raw

    _require(
        all(
            (T[a][b][c] & 1) == target_trace[a][b][c]
            for a in range(16)
            for b in range(16)
            for c in range(16)
        ),
        "F_2 Brent check failed in trace convention",
    )
    print("  F_2 Brent check (trace convention): 4096/4096 PASS")

    eqs = cert["equations"]
    _require(
        len(eqs) == 491 and len(set(eqs)) == 491,
        f"Expected 491 unique equation indices, got {len(eqs)} ({len(set(eqs))} unique)",
    )
    _require(all(0 <= idx < 4096 for idx in eqs), "Equation index out of range [0, 4095]")

    rhs = [0] * 4096
    for a in range(16):
        for b in range(16):
            for c in range(16):
                diff = T[a][b][c] - target_trace[a][b][c]
                _require(diff % 2 == 0, f"Odd Brent residual at ({a}, {b}, {c}): {diff}")
                rhs[256 * a + 16 * b + c] = (diff // 2) & 1

    # Direct XOR Farkas witness check
    acc_u = [[0] * 16 for _ in range(R)]
    acc_v = [[0] * 16 for _ in range(R)]
    acc_w = [[0] * 16 for _ in range(R)]
    acc_rhs = 0
    for idx in eqs:
        a = idx // 256
        b = (idx // 16) % 16
        c = idx % 16
        for r in range(R):
            if V[r][b] and W[r][c]:
                acc_u[r][a] ^= 1
            if U[r][a] and W[r][c]:
                acc_v[r][b] ^= 1
            if U[r][a] and V[r][b]:
                acc_w[r][c] ^= 1
        acc_rhs ^= rhs[idx]

    nz_u = sum(sum(row) for row in acc_u)
    nz_v = sum(sum(row) for row in acc_v)
    nz_w = sum(sum(row) for row in acc_w)
    _require(
        (nz_u, nz_v, nz_w) == (0, 0, 0) and acc_rhs == 1,
        f"XOR certificate failed: vars_xor=({nz_u},{nz_v},{nz_w}), rhs_xor={acc_rhs}",
    )
    print(f"  XOR Farkas certificate (491 unique eqs): vars_xor=({nz_u},{nz_v},{nz_w}), rhs_xor={acc_rhs} PASS")

    # Exact GF(2) ranks of Jacobian J and augmented [J|b]
    rows_J = []
    rows_aug = []
    for a in range(16):
        for b in range(16):
            for c in range(16):
                idx = 256 * a + 16 * b + c
                mask = 0
                for r in range(R):
                    if V[r][b] and W[r][c]:
                        mask |= 1 << (r * 16 + a)
                    if U[r][a] and W[r][c]:
                        mask |= 1 << (752 + r * 16 + b)
                    if U[r][a] and V[r][b]:
                        mask |= 1 << (1504 + r * 16 + c)
                rows_J.append(mask)
                rows_aug.append(mask | (rhs[idx] << 2256))

    rk_J = gf2_rank(rows_J)
    rk_aug = gf2_rank(rows_aug)
    nullity = 2256 - rk_J
    _require(
        rk_J == 2117 and rk_aug == 2118 and nullity == 139,
        f"Unexpected GF(2) ranks: rank(J)={rk_J}, rank([J|b])={rk_aug}, nullity={nullity}",
    )

    # Infinitesimal gauge tangent space over GF(2)
    def pack(dU, dV, dW) -> int:
        m = 0
        for r in range(R):
            for j in range(16):
                if dU[r][j] & 1:
                    m |= 1 << (r * 16 + j)
                if dV[r][j] & 1:
                    m |= 1 << (752 + r * 16 + j)
                if dW[r][j] & 1:
                    m |= 1 << (1504 + r * 16 + j)
        return m

    def matmul4_mod2(A, B):
        out = [0] * 16
        for i in range(4):
            for j in range(4):
                s = 0
                for k in range(4):
                    s ^= A[i * 4 + k] & B[k * 4 + j]
                out[i * 4 + j] = s
        return out

    gauge_vecs = []
    zeros = [[0] * 16 for _ in range(R)]
    for p_i in range(4):
        for q_i in range(4):
            Et = [0] * 16
            Et[q_i * 4 + p_i] = 1
            gauge_vecs.append(
                pack([matmul4_mod2(Et, U[r]) for r in range(R)], zeros, [matmul4_mod2(W[r], Et) for r in range(R)])
            )
            gauge_vecs.append(
                pack([matmul4_mod2(U[r], Et) for r in range(R)], [matmul4_mod2(Et, V[r]) for r in range(R)], zeros)
            )
            gauge_vecs.append(
                pack(zeros, [matmul4_mod2(V[r], Et) for r in range(R)], [matmul4_mod2(Et, W[r]) for r in range(R)])
            )
    for r in range(R):
        dU = [[0] * 16 for _ in range(R)]
        dV = [[0] * 16 for _ in range(R)]
        dW = [[0] * 16 for _ in range(R)]
        dU[r] = U[r][:]
        dV[r] = V[r][:]
        gauge_vecs.append(pack(dU, dV, dW))
        dU = [[0] * 16 for _ in range(R)]
        dV = [[0] * 16 for _ in range(R)]
        dW = [[0] * 16 for _ in range(R)]
        dU[r] = U[r][:]
        dW[r] = W[r][:]
        gauge_vecs.append(pack(dU, dV, dW))

    in_ker = all(((row & g).bit_count() & 1) == 0 for g in gauge_vecs for row in rows_J)
    gdim = gf2_rank(gauge_vecs)
    _require(
        in_ker and gdim == 139 and gdim == nullity,
        f"Gauge check failed: in_ker={in_ker}, gdim={gdim}, nullity={nullity}",
    )
    print(
        f"  Exact GF(2) linear algebra: rank(J)={rk_J}, rank([J|b])={rk_aug}, "
        f"nullity={nullity}, dim(gauge)={gdim} (all_in_ker={in_ker}) PASS"
    )


def matmul_exact(A: list[Fraction], B: list[Fraction], m: int, n: int, p: int) -> list[Fraction]:
    out = [Fraction(0)] * (m * p)
    for i in range(m):
        base_i = i * n
        out_i = i * p
        for k in range(n):
            aik = A[base_i + k]
            if aik != 0:
                base_k = k * p
                for j in range(p):
                    out[out_i + j] += aik * B[base_k + j]
    return out


def compute_cyclic_trace_denoms(
    U: list[list[Fraction]],
    V: list[list[Fraction]],
    W_trace: list[list[Fraction]],
    dims: tuple[int, int, int],
) -> list[dict[int, int]]:
    R = len(U)
    mats = [U, V, W_trace]
    results = []
    for axis in range(3):
        dm, dn, dp = dims[axis:] + dims[:axis]
        A_list, B_list, C_list = mats[axis:] + mats[:axis]
        T_list = [
            matmul_exact(matmul_exact(A_list[r], B_list[r], dm, dn, dp), C_list[r], dm, dp, dm)
            for r in range(R)
        ]
        dens: Counter[int] = Counter()
        for r in range(R):
            Tr = T_list[r]
            for s in range(r + 1, R):
                Ts = T_list[s]
                val = Fraction(0)
                for i in range(dm):
                    for j in range(dm):
                        a = Tr[i * dm + j]
                        if a != 0:
                            val += a * Ts[j * dm + i]
                dens[val.denominator] += 1
        results.append(dict(sorted(dens.items())))
    return results


def mat_inv_exact(M: list[Fraction], d: int) -> list[Fraction]:
    aug = [
        [M[i * d + j] for j in range(d)] + [Fraction(1 if i == j else 0) for j in range(d)]
        for i in range(d)
    ]
    for col in range(d):
        piv = next(r for r in range(col, d) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        scale = aug[col][col]
        aug[col] = [x / scale for x in aug[col]]
        for r in range(d):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][j] - fac * aug[col][j] for j in range(2 * d)]
    return [aug[i][d + j] for i in range(d) for j in range(d)]


def verify_cyclic_trace_obstructions(cache_dir: pathlib.Path | None) -> None:
    print("\n=== 2. Cyclic Trace-Invariant Orbit Obstructions ===")

    # 2a. Lille 4x4x4:48 Z[1/2]
    mpl_bz2 = fetch_or_load("4x4x4_tensor.mpl.bz2", cache_dir)
    mpl = bz2.decompress(mpl_bz2).decode("utf-8")
    tset = mpl.split("TriadSet(", 1)[1]
    triads = tset.split("Triad([")[1:]
    _require(len(triads) == 48, f"Expected 48 triads in Lille scheme, got {len(triads)}")
    U_l, V_l, W_l = [], [], []
    for tb in triads:
        mats_txt = re.findall(r"Matrix\(4,\s*4,\s*(\[\[.*?\]\])\)", tb, flags=re.S)
        _require(len(mats_txt) == 3, f"Expected 3 matrices per triad, got {len(mats_txt)}")
        parsed = [[Fraction(x) for x in re.findall(r"-?\d+(?:/\d+)?", mt)] for mt in mats_txt]
        _require(all(len(row) == 16 for row in parsed), "Expected 16 entries per 4x4 matrix")
        U_l.append(parsed[0])
        V_l.append(parsed[1])
        W_l.append(parsed[2])

    # Verify exact Brent equations on 4x4x4:48 in trace convention
    acc = [[[Fraction(0)] * 16 for _ in range(16)] for _ in range(16)]
    for r in range(48):
        us = [(u, U_l[r][u]) for u in range(16) if U_l[r][u] != 0]
        vs = [(v, V_l[r][v]) for v in range(16) if V_l[r][v] != 0]
        ws = [(w, W_l[r][w]) for w in range(16) if W_l[r][w] != 0]
        for u, uu in us:
            for v, vv in vs:
                uv = uu * vv
                row = acc[u][v]
                for w, ww in ws:
                    row[w] += uv * ww
    mis = 0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    w_star = (d * 4 + a) if b == c else -1
                    row = acc[a * 4 + b][c * 4 + d]
                    for w in range(16):
                        if row[w] != (Fraction(1) if w == w_star else Fraction(0)):
                            mis += 1
    _require(mis == 0, f"Lille 4x4x4:48 Brent check failed with {mis} mismatches")
    lille_denoms = compute_cyclic_trace_denoms(U_l, V_l, W_l, (4, 4, 4))
    _require(
        lille_denoms == [{1: 1000, 2: 128}, {1: 1000, 2: 128}, {1: 1128}],
        f"Unexpected Lille denominator histogram: {lille_denoms}",
    )
    print(f"  Lille 4x4x4:48 Z[1/2] (4096/4096 Brent PASS): axes denoms={lille_denoms} -> 128/1128 halves PASS")

    # Verify denominator-histogram preservation under an explicit non-trivial
    # (P, Q, R) in GL_4(Q)^3 and per-term rescaling (2, 3, 1/6) in (Q*)^(2*48)
    # (exact pairwise invariance of each tr(T_r T_s) follows from the algebraic proof)
    P = [Fraction(x) for x in [2, 1, 0, 1, 0, 3, 1, 0, 1, 0, 2, 1, 0, 1, 1, 2]]
    Q = [Fraction(x) for x in [1, 2, 0, 0, 0, 1, 1, 0, 1, 0, 1, 2, 0, 0, 1, 3]]
    Rm = [Fraction(x) for x in [3, 0, 1, 0, 1, 2, 0, 1, 0, 1, 2, 0, 1, 0, 0, 1]]
    Pi, Qi, Ri = mat_inv_exact(P, 4), mat_inv_exact(Q, 4), mat_inv_exact(Rm, 4)
    U_g = [[x * Fraction(2) for x in matmul_exact(matmul_exact(P, U_l[r], 4, 4, 4), Qi, 4, 4, 4)] for r in range(48)]
    V_g = [[x * Fraction(3) for x in matmul_exact(matmul_exact(Q, V_l[r], 4, 4, 4), Ri, 4, 4, 4)] for r in range(48)]
    W_g = [[x * Fraction(1, 6) for x in matmul_exact(matmul_exact(Rm, W_l[r], 4, 4, 4), Pi, 4, 4, 4)] for r in range(48)]
    lille_gauge_denoms = compute_cyclic_trace_denoms(U_g, V_g, W_g, (4, 4, 4))
    _require(
        lille_gauge_denoms == lille_denoms,
        f"Transformed denominator histogram mismatch: {lille_gauge_denoms} != {lille_denoms}",
    )
    print("  Transformed denominator-histogram preservation under GL_4(Q)^3 x (Q*)^(2*48): IDENTICAL PASS")

    # 2b. 4x4x6:72 Q
    d446 = json.loads(fetch_or_load("4x4x6_m72_Q.json", cache_dir).decode("utf-8"))
    _require(
        d446["n"] == [4, 4, 6] and d446["m"] == 72,
        f"Unexpected 4x4x6:72 header: n={d446.get('n')}, m={d446.get('m')}",
    )
    U446 = [[Fraction(x) for x in row] for row in d446["u"]]
    V446 = [[Fraction(x) for x in row] for row in d446["v"]]
    W446 = [[Fraction(x) for x in row] for row in d446["w"]]
    den446 = compute_cyclic_trace_denoms(U446, V446, W446, (4, 4, 6))
    _require(
        den446 == [{1: 2172, 2: 384}, {1: 2172, 2: 384}, {1: 2556}],
        f"Unexpected 4x4x6:72 denominator histogram: {den446}",
    )
    print(f"  4x4x6:72 Q: axes denoms={den446} -> 384/2556 reduced denom 2 PASS")

    # 2c. 6x6x6:151 Q
    d666 = json.loads(fetch_or_load("6x6x6_m151_Q.json", cache_dir).decode("utf-8"))
    _require(
        d666["n"] == [6, 6, 6] and d666["m"] == 151,
        f"Unexpected 6x6x6:151 header: n={d666.get('n')}, m={d666.get('m')}",
    )
    U666 = [[Fraction(x) for x in row] for row in d666["u"]]
    V666 = [[Fraction(x) for x in row] for row in d666["v"]]
    W666 = [[Fraction(x) for x in row] for row in d666["w"]]
    den666 = compute_cyclic_trace_denoms(U666, V666, W666, (6, 6, 6))
    expected_666 = {1: 10749, 2: 288, 3: 216, 4: 72}
    _require(
        den666 == [expected_666, expected_666, expected_666],
        f"Unexpected 6x6x6:151 denominator histogram: {den666}",
    )
    print(f"  6x6x6:151 Q: axes denoms={den666} -> 288 denom-2, 216 denom-3, 72 denom-4 PASS")


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify exact algebraic obstruction theorems.")
    ap.add_argument(
        "--cache-dir",
        type=pathlib.Path,
        default=None,
        help="Optional directory with cached upstream reference files (otherwise fetched and SHA-256 verified).",
    )
    args = ap.parse_args()
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    verify_mod4_certificate(repo_root, args.cache_dir)
    verify_cyclic_trace_obstructions(args.cache_dir)
    print("\nALL OBSTRUCTION VERIFICATIONS PASSED 100% EXACTLY.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
