// Portable C++20 Exact Brent-Equation Matrix Multiplication Tensor Verifier
//
// Zero floating-point arithmetic anywhere in verification logic.
// Uses strict exact rational parsing (64-bit signed numerators/denominators),
// LCM denominator clearing, explicit 16-bit index limit validation
// (R, m*n, n*p, m*p <= 65535), pre-multiplication __int128 overflow guards
// bounded by LIM = 10^35 (well below INT128_MAX ~ 1.7 * 10^38), and 128-bit
// exact integer accumulation across all (m*n)*(n*p)*(m*p) Brent equations.
//
// Supports both plain .json and gzip-compressed .json.gz tensor certificates.
// Reading .json.gz files invokes the POSIX `gzip` executable directly via
// fork()/execvp("gzip", {"gzip", "-dc", path}) without shell expansion.
//
// Build (zero external C++ libraries required; requires `gzip` on PATH for .gz):
//   clang++ -std=c++20 -O3 -Wall -Wextra verification/verify_tensors.cpp -o verify_tensors
//
// Usage:
//   ./verify_tensors [--threads N] --all [repo_root]
//   ./verify_tensors [--threads N] --file <tensor.json[.gz]> [expected_ring]
//   ./verify_tensors [--threads N] --negtest <base_tensor.json[.gz]> [non_zt_tensor.json[.gz]]

#include <algorithm>
#include <atomic>
#include <cctype>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <sys/wait.h>
#include <thread>
#include <unistd.h>
#include <utility>
#include <vector>

namespace fs = std::filesystem;
using i128 = __int128_t;

static std::string i128_to_str(i128 x) {
    if (x == 0) return "0";
    bool neg = x < 0;
    unsigned __int128 u =
        neg ? (unsigned __int128)(-(x + 1)) + 1 : (unsigned __int128)x;
    std::string s;
    while (u > 0) {
        s.push_back(char('0' + (u % 10)));
        u /= 10;
    }
    if (neg) s.push_back('-');
    std::reverse(s.begin(), s.end());
    return s;
}

static i128 i128_abs(i128 x) { return x < 0 ? -x : x; }

static i128 i128_gcd(i128 a, i128 b) {
    a = i128_abs(a);
    b = i128_abs(b);
    while (b != 0) {
        i128 t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static i128 i128_lcm(i128 a, i128 b) {
    if (a == 0 || b == 0) return 0;
    i128 g = i128_gcd(a, b);
    i128 q = a / g;
    const i128 LIMIT =
        (i128)1000000000000000000ULL * (i128)100000000000000000ULL; // 1e35
    if (b != 0 && q > LIMIT / b) throw std::runtime_error("LCM overflow > 1e35");
    return q * b;
}

struct Rat {
    int64_t num = 0;
    int64_t den = 1;
};

static Rat make_rat(int64_t n, int64_t d) {
    if (d == 0) throw std::runtime_error("Zero denominator");
    if (d < 0) {
        n = -n;
        d = -d;
    }
    if (n == 0) return {0, 1};
    int64_t g = std::gcd(n < 0 ? -n : n, d);
    return {n / g, d / g};
}

static Rat parse_rat_str(const std::string& s) {
    if (s.empty()) throw std::runtime_error("Empty rational string");
    if (s.find('.') != std::string::npos || s.find('e') != std::string::npos ||
        s.find('E') != std::string::npos) {
        throw std::runtime_error("Float literal forbidden: " + s);
    }
    auto slash = s.find('/');
    if (slash == std::string::npos) {
        size_t pos = 0;
        long long n = std::stoll(s, &pos, 10);
        if (pos != s.size()) {
            throw std::runtime_error("Invalid integer string: " + s);
        }
        return make_rat(n, 1);
    }
    std::string sn = s.substr(0, slash);
    std::string sd = s.substr(slash + 1);
    size_t p1 = 0, p2 = 0;
    long long n = std::stoll(sn, &p1, 10);
    long long d = std::stoll(sd, &p2, 10);
    if (p1 != sn.size() || p2 != sd.size()) {
        throw std::runtime_error("Invalid fraction string: " + s);
    }
    return make_rat(n, d);
}

struct Tensor {
    int m = 0, n = 0, p = 0;
    int declared_rank = -1;
    std::string convention;
    std::vector<std::vector<Rat>> U, V, W;
};

struct PortfolioEntry {
    std::string kind;
    std::string format;
    int m = 0, n = 0, p = 0;
    int rank = 0;
    std::string ring;
    std::string cert_file;
    uint64_t expected_eqs = 0;
};

// Minimal strict recursive-descent JSON parser for exact tensor and portfolio files
struct Parser {
    const std::string& s;
    size_t i = 0;

    void ws() {
        while (i < s.size() && std::isspace((unsigned char)s[i])) ++i;
    }

    char peek() {
        ws();
        if (i >= s.size()) throw std::runtime_error("Unexpected EOF");
        return s[i];
    }

    void expect(char c) {
        ws();
        if (i >= s.size() || s[i] != c) {
            throw std::runtime_error(std::string("Expected '") + c +
                                     "' at offset " + std::to_string(i));
        }
        ++i;
    }

    std::string parse_string() {
        expect('"');
        std::string out;
        while (i < s.size() && s[i] != '"') {
            if (s[i] == '\\') {
                ++i;
                if (i >= s.size()) throw std::runtime_error("Bad escape");
                out.push_back(s[i++]);
            } else {
                out.push_back(s[i++]);
            }
        }
        expect('"');
        return out;
    }

    int64_t parse_int(bool reject_float = true) {
        ws();
        size_t start = i;
        if (i < s.size() && (s[i] == '-' || s[i] == '+')) ++i;
        if (i >= s.size() || !std::isdigit((unsigned char)s[i])) {
            throw std::runtime_error("Expected integer at offset " +
                                     std::to_string(start));
        }
        while (i < s.size() && std::isdigit((unsigned char)s[i])) ++i;
        if (reject_float && i < s.size() &&
            (s[i] == '.' || s[i] == 'e' || s[i] == 'E')) {
            throw std::runtime_error(
                "Floating point number forbidden in tensor JSON");
        }
        return std::stoll(s.substr(start, i - start));
    }

    Rat parse_rat() {
        char c = peek();
        if (c == '"') {
            return parse_rat_str(parse_string());
        }
        return make_rat(parse_int(true), 1);
    }

    std::vector<std::vector<Rat>> parse_matrix() {
        expect('[');
        std::vector<std::vector<Rat>> mat;
        if (peek() == ']') {
            expect(']');
            return mat;
        }
        while (true) {
            expect('[');
            std::vector<Rat> row;
            if (peek() != ']') {
                while (true) {
                    row.push_back(parse_rat());
                    if (peek() == ',') {
                        expect(',');
                    } else {
                        break;
                    }
                }
            }
            expect(']');
            mat.push_back(std::move(row));
            if (peek() == ',') {
                expect(',');
            } else {
                break;
            }
        }
        expect(']');
        return mat;
    }

    void skip_value() {
        char c = peek();
        if (c == '"') {
            parse_string();
        } else if (c == '{') {
            expect('{');
            if (peek() != '}') {
                while (true) {
                    parse_string();
                    expect(':');
                    skip_value();
                    if (peek() == ',') {
                        expect(',');
                    } else {
                        break;
                    }
                }
            }
            expect('}');
        } else if (c == '[') {
            expect('[');
            if (peek() != ']') {
                while (true) {
                    skip_value();
                    if (peek() == ',') {
                        expect(',');
                    } else {
                        break;
                    }
                }
            }
            expect(']');
        } else {
            while (i < s.size() && s[i] != ',' && s[i] != '}' && s[i] != ']' &&
                   !std::isspace((unsigned char)s[i])) {
                ++i;
            }
        }
    }

    Tensor parse_tensor() {
        Tensor t;
        expect('{');
        bool has_fmt = false, has_u = false, has_v = false, has_w = false;
        if (peek() != '}') {
            while (true) {
                std::string k = parse_string();
                expect(':');
                if (k == "format") {
                    expect('[');
                    t.m = (int)parse_int(true);
                    expect(',');
                    t.n = (int)parse_int(true);
                    expect(',');
                    t.p = (int)parse_int(true);
                    expect(']');
                    has_fmt = true;
                } else if (k == "rank") {
                    t.declared_rank = (int)parse_int(true);
                } else if (k == "convention") {
                    t.convention = parse_string();
                } else if (k == "U") {
                    t.U = parse_matrix();
                    has_u = true;
                } else if (k == "V") {
                    t.V = parse_matrix();
                    has_v = true;
                } else if (k == "W") {
                    t.W = parse_matrix();
                    has_w = true;
                } else {
                    skip_value();
                }
                if (peek() == ',') {
                    expect(',');
                } else {
                    break;
                }
            }
        }
        expect('}');
        if (!has_fmt || !has_u || !has_v || !has_w) {
            throw std::runtime_error(
                "Missing required tensor keys (format/U/V/W)");
        }
        return t;
    }

    PortfolioEntry parse_portfolio_entry(const std::string& kind) {
        PortfolioEntry e;
        e.kind = kind;
        expect('{');
        if (peek() != '}') {
            while (true) {
                std::string k = parse_string();
                expect(':');
                if (k == "format") {
                    e.format = parse_string();
                } else if (k == "dims") {
                    expect('[');
                    e.m = (int)parse_int(false);
                    expect(',');
                    e.n = (int)parse_int(false);
                    expect(',');
                    e.p = (int)parse_int(false);
                    expect(']');
                } else if (k == "rank") {
                    e.rank = (int)parse_int(false);
                } else if (k == "ring") {
                    e.ring = parse_string();
                } else if (k == "certificate_file") {
                    e.cert_file = parse_string();
                } else if (k == "brent_equations") {
                    e.expected_eqs = (uint64_t)parse_int(false);
                } else {
                    skip_value();
                }
                if (peek() == ',') {
                    expect(',');
                } else {
                    break;
                }
            }
        }
        expect('}');
        return e;
    }

    std::vector<PortfolioEntry> parse_portfolio() {
        std::vector<PortfolioEntry> entries;
        expect('{');
        if (peek() != '}') {
            while (true) {
                std::string k = parse_string();
                expect(':');
                if (k == "global_schemes" || k == "global_world_records" ||
                    k == "ring_specific_zt_records") {
                    std::string kind =
                        (k == "ring_specific_zt_records") ? "ZT_RING" : "GLOBAL";
                    expect('[');
                    if (peek() != ']') {
                        while (true) {
                            entries.push_back(parse_portfolio_entry(kind));
                            if (peek() == ',') {
                                expect(',');
                            } else {
                                break;
                            }
                        }
                    }
                    expect(']');
                } else {
                    skip_value();
                }
                if (peek() == ',') {
                    expect(',');
                } else {
                    break;
                }
            }
        }
        expect('}');
        return entries;
    }
};

struct VerifyResult {
    bool ok = false;
    std::string error;
    int m = 0, n = 0, p = 0, R = 0;
    std::string convention;
    std::string exact_ring;
    uint64_t total_eqs = 0;
    uint64_t mismatches = 0;
    int zero_terms = 0;
    std::string common_D;
};

static bool is_pow2(int64_t x) { return x > 0 && (x & (x - 1)) == 0; }

static bool ring_compatible(const std::string& actual,
                            const std::string& claimed) {
    if (claimed.empty()) return true;
    auto level = [](const std::string& r) -> int {
        if (r == "ZT") return 0;
        if (r == "Z") return 1;
        if (r == "Z[1/2]" || r == "Z12") return 2;
        if (r == "Q") return 3;
        return -1;
    };
    int a = level(actual), c = level(claimed);
    if (a < 0 || c < 0) return false;
    return a <= c;
}

static VerifyResult verify_tensor(const Tensor& t,
                                  const std::string& expected_ring = "",
                                  int num_threads = 8) {
    VerifyResult res;
    res.m = t.m;
    res.n = t.n;
    res.p = t.p;
    res.convention = t.convention;

    if (t.m <= 0 || t.n <= 0 || t.p <= 0) {
        res.error = "Invalid non-positive format dimensions";
        return res;
    }
    if (t.convention != "direct" && t.convention != "trace") {
        res.error = "Unknown convention: " + t.convention;
        return res;
    }
    size_t R = t.U.size();
    res.R = (int)R;
    if (t.V.size() != R || t.W.size() != R) {
        res.error = "Mismatched rank between U, V, W";
        return res;
    }
    if (t.declared_rank != -1 && t.declared_rank != (int)R) {
        res.error = "Declared rank != U.size()";
        return res;
    }
    size_t mn = (size_t)t.m * t.n;
    size_t np = (size_t)t.n * t.p;
    size_t mp = (size_t)t.m * t.p;
    if (R > 65535 || mn > 65535 || np > 65535 || mp > 65535) {
        res.error = "Dimension or rank exceeds supported 16-bit index limit (65535)";
        return res;
    }

    bool all_zt = true, all_z = true, all_z12 = true;
    for (size_t r = 0; r < R; ++r) {
        if (t.U[r].size() != mn || t.V[r].size() != np || t.W[r].size() != mp) {
            res.error = "Row dimension mismatch at term " + std::to_string(r);
            return res;
        }
        auto check_row = [&](const std::vector<Rat>& row) {
            bool any_nz = false;
            for (const auto& q : row) {
                if (q.num != 0) any_nz = true;
                if (q.den != 1) {
                    all_zt = false;
                    all_z = false;
                    if (!is_pow2(q.den)) all_z12 = false;
                } else {
                    if (q.num < -1 || q.num > 1) all_zt = false;
                }
            }
            return any_nz;
        };
        bool nz_u = check_row(t.U[r]);
        bool nz_v = check_row(t.V[r]);
        bool nz_w = check_row(t.W[r]);
        if (!nz_u || !nz_v || !nz_w) res.zero_terms++;
    }

    if (all_zt) res.exact_ring = "ZT";
    else if (all_z) res.exact_ring = "Z";
    else if (all_z12) res.exact_ring = "Z[1/2]";
    else res.exact_ring = "Q";

    if (!expected_ring.empty() && !ring_compatible(res.exact_ring, expected_ring)) {
        res.error = "Ring mismatch: actual=" + res.exact_ring +
                    " not in claimed=" + expected_ring;
        return res;
    }

    struct NZ {
        uint16_t idx;
        i128 val;
    };
    std::vector<std::vector<NZ>> U_by_u(mn);
    std::vector<std::vector<NZ>> V_nz(R), W_nz(R);
    std::vector<i128> D_r(R, 1);
    i128 D = 1;
    std::vector<i128> max_u(R, 0), max_v(R, 0), max_w(R, 0);

    try {
        const i128 LIM =
            (i128)1000000000000000000ULL * (i128)100000000000000000ULL;
        for (size_t r = 0; r < R; ++r) {
            i128 du = 1, dv = 1, dw = 1;
            for (const auto& q : t.U[r]) du = i128_lcm(du, q.den);
            for (const auto& q : t.V[r]) dv = i128_lcm(dv, q.den);
            for (const auto& q : t.W[r]) dw = i128_lcm(dw, q.den);

            if (du > LIM / dv) throw std::runtime_error("du*dv overflow");
            i128 duv = du * dv;
            if (duv > LIM / dw) throw std::runtime_error("du*dv*dw overflow");
            D_r[r] = duv * dw;
            D = i128_lcm(D, D_r[r]);

            for (size_t u = 0; u < mn; ++u) {
                if (t.U[r][u].num != 0) {
                    i128 mult = du / t.U[r][u].den;
                    i128 abs_num = i128_abs((i128)t.U[r][u].num);
                    if (abs_num > LIM / mult) throw std::runtime_error("Overflow (U scaled numerator)");
                    i128 val = (i128)t.U[r][u].num * mult;
                    U_by_u[u].push_back({(uint16_t)r, val});
                    if (i128_abs(val) > max_u[r]) max_u[r] = i128_abs(val);
                }
            }
            for (size_t v = 0; v < np; ++v) {
                if (t.V[r][v].num != 0) {
                    i128 mult = dv / t.V[r][v].den;
                    i128 abs_num = i128_abs((i128)t.V[r][v].num);
                    if (abs_num > LIM / mult) throw std::runtime_error("Overflow (V scaled numerator)");
                    i128 val = (i128)t.V[r][v].num * mult;
                    V_nz[r].push_back({(uint16_t)v, val});
                    if (i128_abs(val) > max_v[r]) max_v[r] = i128_abs(val);
                }
            }
            for (size_t w = 0; w < mp; ++w) {
                if (t.W[r][w].num != 0) {
                    i128 mult = dw / t.W[r][w].den;
                    i128 abs_num = i128_abs((i128)t.W[r][w].num);
                    if (abs_num > LIM / mult) throw std::runtime_error("Overflow (W scaled numerator)");
                    i128 val = (i128)t.W[r][w].num * mult;
                    W_nz[r].push_back({(uint16_t)w, val});
                    if (i128_abs(val) > max_w[r]) max_w[r] = i128_abs(val);
                }
            }
        }
        // Provable zero-overflow check on sum_r |scale_r * u * v * w|
        i128 worst_sum = 0;
        for (size_t r = 0; r < R; ++r) {
            i128 sc = D / D_r[r];
            if (max_u[r] == 0 || max_v[r] == 0 || max_w[r] == 0) continue;
            if (sc > LIM / max_u[r]) throw std::runtime_error("Overflow (sc*u)");
            i128 t1 = sc * max_u[r];
            if (t1 > LIM / max_v[r]) throw std::runtime_error("Overflow (t1*v)");
            i128 t2 = t1 * max_v[r];
            if (t2 > LIM / max_w[r]) throw std::runtime_error("Overflow (t2*w)");
            i128 t3 = t2 * max_w[r];
            if (worst_sum > LIM - t3) throw std::runtime_error("Overflow (sum)");
            worst_sum += t3;
        }
    } catch (const std::exception& e) {
        res.error = std::string("Denominator/overflow guard error: ") + e.what();
        return res;
    }

    res.common_D = i128_to_str(D);
    std::vector<i128> scale_r(R);
    for (size_t r = 0; r < R; ++r) scale_r[r] = D / D_r[r];

    bool is_direct = (t.convention == "direct");
    std::atomic<size_t> next_u{0};
    std::atomic<uint64_t> total_mismatches{0};
    std::atomic<uint64_t> total_eqs{0};

    int nthreads = std::max(1, std::min(num_threads, (int)mn));
    std::vector<std::thread> threads;
    threads.reserve((size_t)nthreads);

    for (int tid = 0; tid < nthreads; ++tid) {
        threads.emplace_back([&]() {
            std::vector<i128> acc(np * mp, 0);
            uint64_t local_mis = 0;
            uint64_t local_eqs = 0;
            while (true) {
                size_t u = next_u.fetch_add(1, std::memory_order_relaxed);
                if (u >= mn) break;
                std::fill(acc.begin(), acc.end(), (i128)0);
                for (const auto& ue : U_by_u[u]) {
                    size_t r = ue.idx;
                    i128 su = ue.val * scale_r[r];
                    const auto& vr = V_nz[r];
                    const auto& wr = W_nz[r];
                    for (const auto& ve : vr) {
                        i128 suv = su * ve.val;
                        i128* row = &acc[(size_t)ve.idx * mp];
                        for (const auto& we : wr) {
                            row[we.idx] += suv * we.val;
                        }
                    }
                }
                int a = (int)(u / (size_t)t.n);
                int b = (int)(u % (size_t)t.n);
                for (size_t v = 0; v < np; ++v) {
                    int c = (int)(v / (size_t)t.p);
                    int d = (int)(v % (size_t)t.p);
                    int w_star = (b == c)
                                     ? (is_direct ? (a * t.p + d) : (d * t.m + a))
                                     : -1;
                    const i128* row = &acc[v * mp];
                    for (size_t w = 0; w < mp; ++w) {
                        i128 target = ((int)w == w_star) ? D : (i128)0;
                        if (row[w] != target) ++local_mis;
                    }
                }
                local_eqs += (uint64_t)np * (uint64_t)mp;
            }
            total_mismatches.fetch_add(local_mis, std::memory_order_relaxed);
            total_eqs.fetch_add(local_eqs, std::memory_order_relaxed);
        });
    }
    for (auto& th : threads) th.join();

    res.total_eqs = total_eqs.load();
    res.mismatches = total_mismatches.load();
    uint64_t expected_eqs = (uint64_t)mn * (uint64_t)np * (uint64_t)mp;
    if (res.total_eqs != expected_eqs) {
        res.error = "Equation count mismatch";
        return res;
    }
    if (res.mismatches == 0 && res.zero_terms == 0) {
        res.ok = true;
    } else if (res.mismatches > 0) {
        res.error = "Brent residual mismatches: " + std::to_string(res.mismatches);
    } else {
        res.error = "Contains zero rank-1 terms: " + std::to_string(res.zero_terms);
    }
    return res;
}

static std::string read_file_bytes(const std::string& path) {
    bool is_gz = path.size() >= 3 && path.compare(path.size() - 3, 3, ".gz") == 0;
    if (!is_gz) {
        std::ifstream ifs(path, std::ios::binary);
        if (!ifs) throw std::runtime_error("Cannot open file: " + path);
        std::ostringstream oss;
        oss << ifs.rdbuf();
        return oss.str();
    }
    // Safe fork + execvp("gzip", {"gzip", "-dc", path}) without shell invocation
    int pipefd[2];
    if (pipe(pipefd) != 0) throw std::runtime_error("pipe() failed");
    pid_t pid = fork();
    if (pid < 0) {
        close(pipefd[0]);
        close(pipefd[1]);
        throw std::runtime_error("fork() failed");
    }
    if (pid == 0) {
        close(pipefd[0]);
        dup2(pipefd[1], STDOUT_FILENO);
        close(pipefd[1]);
        char arg0[] = "gzip";
        char arg1[] = "-dc";
        std::vector<char> path_buf(path.begin(), path.end());
        path_buf.push_back('\0');
        char* argv_exec[] = {arg0, arg1, path_buf.data(), nullptr};
        execvp("gzip", argv_exec);
        _exit(127);
    }
    close(pipefd[1]);
    std::string out;
    char buf[65536];
    ssize_t nread = 0;
    while ((nread = read(pipefd[0], buf, sizeof(buf))) > 0) {
        out.append(buf, (size_t)nread);
    }
    close(pipefd[0]);
    int status = 0;
    waitpid(pid, &status, 0);
    if (!WIFEXITED(status) || WEXITSTATUS(status) != 0) {
        throw std::runtime_error("gzip decompression failed for: " + path);
    }
    return out;
}

static Tensor load_tensor_file(const std::string& path) {
    std::string content = read_file_bytes(path);
    Parser parser{content};
    return parser.parse_tensor();
}

int main(int argc, char** argv) {
    int nthreads = (int)std::max(1u, std::thread::hardware_concurrency());
    std::vector<std::string> pos;
    for (int i = 1; i < argc; ++i) {
        std::string arg = argv[i];
        if (arg == "--threads") {
            if (i + 1 >= argc) {
                std::cerr << "--threads requires a positive integer argument\n";
                return 2;
            }
            nthreads = std::stoi(argv[++i]);
            if (nthreads < 1) {
                std::cerr << "--threads must be >= 1\n";
                return 2;
            }
        } else {
            pos.push_back(arg);
        }
    }
    if (pos.empty()) {
        std::cerr
            << "Usage:\n"
            << "  verify_tensors [--threads N] --all [repo_root]\n"
            << "  verify_tensors [--threads N] --file <tensor.json[.gz]> [expected_ring]\n"
            << "  verify_tensors [--threads N] --negtest <base.json[.gz]> [non_zt.json[.gz]]\n";
        return 2;
    }
    std::string mode = pos[0];

    if (mode == "--file" && pos.size() >= 2) {
        std::string path = pos[1];
        std::string expected_ring = (pos.size() >= 3) ? pos[2] : "";
        Tensor t = load_tensor_file(path);
        VerifyResult r = verify_tensor(t, expected_ring, nthreads);
        std::cout << (r.ok ? "PASS" : "FAIL") << "\t" << r.m << "x" << r.n
                  << "x" << r.p << "\tR=" << r.R << "\tring=" << r.exact_ring
                  << "\tconv=" << r.convention << "\tD=" << r.common_D
                  << "\teqs=" << r.total_eqs << "\tmis=" << r.mismatches
                  << "\tzt=" << r.zero_terms;
        if (!r.error.empty()) std::cout << "\terr=" << r.error;
        std::cout << "\n";
        return r.ok ? 0 : 1;
    }

    if (mode == "--negtest" && pos.size() >= 2) {
        std::string path = pos[1];
        Tensor base = load_tensor_file(path);
        auto base_res = verify_tensor(base, "", nthreads);
        if (!base_res.ok) {
            std::cerr << "Base tensor for negtest failed unexpectedly: "
                      << base_res.error << "\n";
            return 1;
        }
        std::cout << "BASE_OK " << base.m << "x" << base.n << "x" << base.p
                  << " R=" << base_res.R << " ring=" << base_res.exact_ring
                  << " eqs=" << base_res.total_eqs << "\n";

        int passed_controls = 0;

        // 1. 1-entry +1 perturbation
        {
            Tensor t = base;
            t.U[0][0] = make_rat(t.U[0][0].num + t.U[0][0].den, t.U[0][0].den);
            auto r = verify_tensor(t, "", nthreads);
            std::cout << "NEG1_ENTRY_PLUS1: rejected="
                      << (!r.ok ? "YES" : "NO") << " mismatches=" << r.mismatches
                      << " err=" << r.error << "\n";
            if (!r.ok && r.mismatches > 0) passed_controls++;
        }
        // 2. Sign flip on a nonzero entry
        {
            Tensor t = base;
            bool flipped = false;
            for (auto& q : t.V[0]) {
                if (q.num != 0) {
                    q.num = -q.num;
                    flipped = true;
                    break;
                }
            }
            if (!flipped) throw std::runtime_error("No nonzero entry in V[0]");
            auto r = verify_tensor(t, "", nthreads);
            std::cout << "NEG2_SIGN_FLIP: rejected=" << (!r.ok ? "YES" : "NO")
                      << " mismatches=" << r.mismatches << " err=" << r.error
                      << "\n";
            if (!r.ok && r.mismatches > 0) passed_controls++;
        }
        // 3. Denominator tweak (multiply a nonzero entry by 2/3)
        {
            Tensor t = base;
            for (auto& q : t.W[0]) {
                if (q.num != 0) {
                    q = make_rat(q.num * 2, q.den * 3);
                    break;
                }
            }
            auto r = verify_tensor(t, "", nthreads);
            std::cout << "NEG3_DENOM_TWEAK: rejected="
                      << (!r.ok ? "YES" : "NO") << " mismatches=" << r.mismatches
                      << " err=" << r.error << "\n";
            if (!r.ok && r.mismatches > 0) passed_controls++;
        }
        // 4. Dropped rank-1 term
        {
            Tensor t = base;
            t.U.pop_back();
            t.V.pop_back();
            t.W.pop_back();
            t.declared_rank = (int)t.U.size();
            auto r = verify_tensor(t, "", nthreads);
            std::cout << "NEG4_DROPPED_TERM: rejected="
                      << (!r.ok ? "YES" : "NO") << " mismatches=" << r.mismatches
                      << " err=" << r.error << "\n";
            if (!r.ok && r.mismatches > 0) passed_controls++;
        }
        // 5. Wrong ring label (claim ZT on a non-ZT tensor)
        {
            std::string qpath = (pos.size() >= 3) ? pos[2] : path;
            Tensor t = load_tensor_file(qpath);
            auto r = verify_tensor(t, "ZT", nthreads);
            std::cout << "NEG5_WRONG_RING_LABEL: rejected="
                      << (!r.ok ? "YES" : "NO") << " actual=" << r.exact_ring
                      << " claimed=ZT err=" << r.error << "\n";
            if (!r.ok) passed_controls++;
        }
        // 6. Permuted column index in W
        {
            Tensor t = base;
            for (auto& row : t.W) std::swap(row[0], row[1]);
            auto r = verify_tensor(t, "", nthreads);
            std::cout << "NEG6_PERMUTED_INDEX: rejected="
                      << (!r.ok ? "YES" : "NO") << " mismatches=" << r.mismatches
                      << " err=" << r.error << "\n";
            if (!r.ok && r.mismatches > 0) passed_controls++;
        }
        // 7. Wrong convention (trace <-> direct)
        {
            Tensor t = base;
            t.convention = (t.convention == "direct") ? "trace" : "direct";
            auto r = verify_tensor(t, "", nthreads);
            std::cout << "NEG7_WRONG_CONVENTION: rejected="
                      << (!r.ok ? "YES" : "NO") << " mismatches=" << r.mismatches
                      << " err=" << r.error << "\n";
            if (!r.ok && r.mismatches > 0) passed_controls++;
        }

        std::cout << "NEGATIVE_CONTROLS_PASSED: " << passed_controls << "/7\n";
        return (passed_controls == 7) ? 0 : 1;
    }

    if (mode == "--all") {
        fs::path root = (pos.size() >= 2) ? fs::path(pos[1]) : fs::current_path();
        fs::path port_path = root / "data" / "FINAL_PORTFOLIO.json";
        std::string port_text = read_file_bytes(port_path.string());
        Parser parser{port_text};
        auto entries = parser.parse_portfolio();

        int global_total = 0, global_pass = 0;
        int zt_total = 0, zt_pass = 0;
        int failed = 0;
        uint64_t global_eqs = 0, zt_eqs = 0;

        for (const auto& e : entries) {
            fs::path cpath = root / e.cert_file;
            if (e.kind == "GLOBAL") ++global_total;
            else ++zt_total;

            try {
                Tensor t = load_tensor_file(cpath.string());
                VerifyResult r = verify_tensor(t, e.ring, nthreads);
                bool dim_ok = (r.m == e.m && r.n == e.n && r.p == e.p);
                bool rank_ok = (r.R == e.rank);
                bool eqs_ok = (e.expected_eqs == 0 || r.total_eqs == e.expected_eqs);
                bool exact_ring_match = (r.exact_ring == e.ring);
                bool all_ok = r.ok && dim_ok && rank_ok && eqs_ok;

                if (e.kind == "GLOBAL") {
                    global_eqs += r.total_eqs;
                    if (all_ok) ++global_pass;
                } else {
                    zt_eqs += r.total_eqs;
                    if (all_ok) ++zt_pass;
                }
                if (!all_ok) ++failed;

                std::cout << (all_ok ? "PASS" : "FAIL") << "\t" << e.kind
                          << "\t" << e.format << "\tR=" << r.R
                          << "\tclaimed=" << e.ring << "\tactual=" << r.exact_ring
                          << (exact_ring_match ? "" : "(STRICTER)")
                          << "\tconv=" << r.convention << "\tD=" << r.common_D
                          << "\teqs=" << r.total_eqs << "\tmis=" << r.mismatches
                          << "\tzt=" << r.zero_terms;
                if (!r.error.empty()) std::cout << "\terr=" << r.error;
                std::cout << "\n";
            } catch (const std::exception& ex) {
                ++failed;
                std::cout << "FAIL\t" << e.kind << "\t" << e.format
                          << "\texception=" << ex.what() << "\n";
            }
        }

        std::cout << "SUMMARY_GLOBAL\t" << global_pass << "/" << global_total
                  << "\teqs=" << global_eqs << "\n";
        std::cout << "SUMMARY_ZT_RING\t" << zt_pass << "/" << zt_total
                  << "\teqs=" << zt_eqs << "\n";
        std::cout << "SUMMARY_TOTAL\t" << (global_pass + zt_pass) << "/"
                  << (global_total + zt_total)
                  << "\teqs=" << (global_eqs + zt_eqs)
                  << "\tfailed=" << failed << "\n";
        return (failed == 0 && global_pass == 49 && zt_pass == 2) ? 0 : 1;
    }

    std::cerr << "Invalid arguments\n";
    return 2;
}
