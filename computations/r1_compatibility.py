#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AHM V · R-1 的代数核验（模型层）。

几何命题 R-1 是：AHM II 的均匀化对应 Theta 与两边的 Lefschetz sl2 交换。
本脚本不能替代几何核对；它验证的是**一旦 Theta 被认成 Lagrange 比较矩阵 U**，
代数部分（Hermite 性、Bezout–Lagrange、L 对交型的自伴性、Hodge–Riemann 伴性、
传递后的 sl2 关系）全部成立。输出会明确写出"几何输入是开着的"。

运行：python -B r1_compatibility.py
"""
import numpy as np

rng = np.random.default_rng(20261204)
TOL = 1e-10


def esym(g):
    n = len(g)
    s = np.zeros(n + 1, dtype=complex)
    s[0] = 1.0
    for x in g:
        for k in range(n, 0, -1):
            s[k] = s[k] + s[k - 1] * x
    return s


def qint(r):
    # [r]_{-1} = sum_{k=0}^{r-1} (-1)^{r-1-2k}
    if r <= 0:
        return 0
    return sum((-1) ** (r - 1 - 2 * k) for k in range(r))


def htx_matrix(g):
    n = len(g)
    s = esym(g)
    M = np.zeros((n, n), dtype=complex)
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if i <= j:
                M[i - 1, j - 1] = sum(qint(n + i - j - 2 * l) * s[j - i + l] * s[n - l]
                                      for l in range(min(i - 1, n - j) + 1))
            else:
                M[i - 1, j - 1] = sum(qint(n + j - i - 2 * l) * s[l] * s[n + j - i - l]
                                      for l in range(min(j - 1, n - i) + 1))
    return M / s[n]


def lagrange_U(g):
    n = len(g)
    U = np.zeros((n, n), dtype=complex)
    for k in range(n):
        # P_k = prod_{j != k} (x - g_j), coefficients ascending
        coeffs = np.array([1.0 + 0j])
        for j in range(n):
            if j != k:
                coeffs = np.convolve(coeffs, np.array([-g[j], 1.0]))
        U[:, k] = coeffs
    return U


def model_sl2(n):
    """H^*(P^{n-1}) 的组合 sl2：L = x·，Lambda x^k = k(N-k+1)x^{k-1}，N = n-1。"""
    N = n - 1
    L = np.zeros((n, n), dtype=complex)
    for k in range(N):
        L[k + 1, k] = 1.0
    Lam = np.zeros((n, n), dtype=complex)
    for k in range(1, n):
        Lam[k - 1, k] = k * (N - k + 1)
    Th = np.diag([2.0 * k - N for k in range(n)]).astype(complex)
    return L, Lam, Th


def hr_form(n):
    import math
    N = n - 1
    return np.diag([math.factorial(k) * math.factorial(N) / math.factorial(N - k)
                    for k in range(n)]).astype(complex)


def run(n):
    phi = rng.uniform(0, 2 * np.pi, n)
    g = np.exp(1j * phi)
    M = htx_matrix(g)
    U = lagrange_U(g)
    L, Lam, Th = model_sl2(n)
    C = hr_form(n)

    checks = {}
    checks["M Hermitian"] = np.max(np.abs(M - M.conj().T)) < TOL
    checks["M = (-1)^(n-1) U U*"] = np.max(np.abs((-1) ** (n - 1) * M - U @ U.conj().T)) < TOL
    checks["C positive definite"] = np.min(np.real(np.linalg.eigvals(C))) > -TOL
    checks["M invertible"] = abs(np.linalg.det(M)) > TOL
    checks["C Lambda = L^T C (HR)"] = np.max(np.abs(C @ Lam - L.conj().T @ C)) < TOL
    checks["sl2 relations"] = (np.max(np.abs(Th @ L - L @ Th - 2 * L)) < TOL
                               and np.max(np.abs(Th @ Lam - Lam @ Th + 2 * Lam)) < TOL
                               and np.max(np.abs(L @ Lam - Lam @ L - Th)) < TOL)
    # 传递：用 U 作为基变换，Lambda' = U^{-1} Lambda U
    Ui = np.linalg.inv(U)
    Lp, Lamp, Thp = Ui @ L @ U, Ui @ Lam @ U, Ui @ Th @ U
    checks["transferred sl2"] = (np.max(np.abs(Thp @ Lp - Lp @ Thp - 2 * Lp)) < TOL
                                 and np.max(np.abs(Lp @ Lamp - Lamp @ Lp - Thp)) < TOL)
    # 交型在单位圆上正定（tempered）
    ev = np.linalg.eigvalsh((-1) ** (n - 1) * M)
    checks["tempered: (-1)^(n-1)M positive"] = ev.min() > -TOL
    return checks


def main():
    print("== AHM V · R-1 algebraic core (model level) ==")
    ok = True
    for n in (3, 4, 5, 6):
        checks = run(n)
        for name, val in checks.items():
            print(f"  n={n}  {name:32s} {'PASS' if val else 'FAIL'}")
            ok = ok and val
    print()
    print("NOTE: the geometric input of R-1 (that the Tian-Xiao / Helm-Tian-Xiao")
    print("      correspondence Theta is the Lagrange comparison U on the pi-part)")
    print("      is NOT verified here; this script certifies the algebra after it.")
    if not ok:
        raise SystemExit(1)
    print("ALL PASS (algebra)")


if __name__ == "__main__":
    main()
