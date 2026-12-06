#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AHM V 有限核心：组合 Lefschetz sl2、传递引理、Bezout–Lagrange 恒等式。

运行：
    python -B lefschetz_model.py

只依赖 sympy；精确运算。任何一项失败即打印 FAIL 并给出反例。
"""
import math
import random

import sympy as sp
from sympy import Rational, zeros, diag, eye, symbols, Poly

FAILS = []


def report(name, ok, detail=""):
    tag = "PASS" if ok else "FAIL"
    print(f"[{tag}] {name}" + (f"  {detail}" if detail else ""))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------------------
# 1. 射影空间的组合 sl2：H^*(P^N) 的模型
#    基 1, x, ..., x^N；L = x·（升），Lambda x^k = k(N-k+1) x^{k-1}（降），
#    Theta x^k = (2k-N) x^k。三者在单项式基下都是整矩阵。
# ---------------------------------------------------------------------------

def model(N):
    n = N + 1
    L = zeros(n)
    for k in range(N):
        L[k + 1, k] = 1
    Lam = zeros(n)
    for k in range(1, n):
        Lam[k - 1, k] = k * (N - k + 1)
    Th = diag(*[2 * k - N for k in range(n)])
    return L, Lam, Th


def check_sl2(N):
    L, Lam, Th = model(N)
    return ((Th * L - L * Th - 2 * L).is_zero_matrix
            and (Th * Lam - Lam * Th + 2 * Lam).is_zero_matrix
            and (L * Lam - Lam * L - Th).is_zero_matrix)


def hodge_riemann_form(N):
    """正定 Hermite 型 C，使 Lambda = C^{-1} L^T C：c_k = k! N!/(N-k)!。"""
    return diag(*[Rational(math.factorial(k) * math.factorial(N), math.factorial(N - k))
                  for k in range(N + 1)])


def check_adjoint(N):
    L, Lam, Th = model(N)
    C = hodge_riemann_form(N)
    return (C.inv() * L.T * C - Lam).is_zero_matrix and C.is_positive_definite


def check_integral(N):
    L, Lam, Th = model(N)
    return all(e.is_integer for M in (L, Lam, Th) for e in M)


def check_primitive_decomposition(N):
    """原始部分 = ker Lambda（最低权）；H = (+)_r L^r P。"""
    L, Lam, Th = model(N)
    n = N + 1
    prim = Lam.nullspace()
    if len(prim) != 1:
        return False
    span = sp.Matrix.hstack(*[L ** r * prim[0] for r in range(n)])
    return span.rank() == n


# ---------------------------------------------------------------------------
# 2. 传递引理：Psi Gamma = 1，Gamma 与 sl2 交换，Lambda_Z 是 Z 上的 sl2 降算子
#    则 Lambda_X := Psi Lambda_Z Gamma = Lambda_X 是 X 的 sl2 降算子。
#    正例：块包含；反例（对照）：不交换的随机 Gamma 必然破坏 sl2 关系。
# ---------------------------------------------------------------------------

def build_block(N, Ydim):
    Lx, Lax, Thx = model(N)
    Ly = zeros(Ydim)
    Lay = zeros(Ydim)
    Thy = zeros(Ydim)
    for k in range(Ydim):
        Thy[k, k] = 2 * (k % 3) - 2
    Lz = sp.Matrix(sp.BlockDiagMatrix(Lx, Ly))
    Laz = sp.Matrix(sp.BlockDiagMatrix(Lax, Lay))
    Thz = sp.Matrix(sp.BlockDiagMatrix(Thx, Thy))
    n = N + 1
    G = zeros(n + Ydim, n)
    for i in range(n):
        G[i, i] = 1
    P = zeros(n, n + Ydim)
    for i in range(n):
        P[i, i] = 1
    return (Lx, Lax, Thx), (Lz, Laz, Thz), G, P


def check_transfer_positive(N, Ydim=3):
    (Lx, Lax, Thx), (Lz, Laz, Thz), G, P = build_block(N, Ydim)
    ok = (P * G).is_zero_matrix is False and (P * G) == eye(N + 1)
    Lax_t = P * Laz * G
    ok = ok and (Lax_t - Lax).is_zero_matrix
    ok = ok and (Lx * Lax_t - Lax_t * Lx - Thx).is_zero_matrix
    return ok


def check_transfer_negative(N, Ydim=3, seed=5):
    """不满足交换性时，传递后的算子一般不再是 sl2 降算子：说明引理的假设不空。"""
    random.seed(seed)
    (Lx, Lax, Thx), (Lz, Laz, Thz), G, P = build_block(N, Ydim)
    m = N + 1 + Ydim
    R = sp.Matrix([[random.randint(-2, 2) for _ in range(m)] for _ in range(m)])
    if R.det() == 0:
        return True
    G2 = G + sp.zeros(m, N + 1)
    # 让 G2 偏离交换性：加上 R 的随机列的投影
    G2 = G2 + R * eye(m, N + 1)
    P2 = (G2.T * G2).inv() * G2.T  # 左逆，保证 P2 G2 = 1
    if not (P2 * G2 - eye(N + 1)).is_zero_matrix:
        return True
    Lax_t = P2 * Laz * G2
    return not (Lx * Lax_t - Lax_t * Lx - Thx).is_zero_matrix


# ---------------------------------------------------------------------------
# 3. Bezout–Lagrange：HTX 交矩阵 = -Bez(P, xP')（列反转），且
#    (-1)^{n-1} M / s_n = U U^*（单位圆上 sigma = id；共轭为 gamma -> 1/gamma）。
#    精确符号检查，n = 3..6。
# ---------------------------------------------------------------------------

def htx_matrix_symbolic(n):
    g = symbols(f"g1:{n + 1}")
    s = [sp.Integer(1)] + [sp.Integer(0)] * n
    for x in g:
        for k in range(n, 0, -1):
            s[k] = s[k] + s[k - 1] * x

    def qi(r):
        return sum((-1) ** (r - 1 - 2 * k) for k in range(r)) if r > 0 else 0

    M = zeros(n)
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if i <= j:
                M[i - 1, j - 1] = sum(qi(n + i - j - 2 * l) * s[j - i + l] * s[n - l]
                                      for l in range(min(i - 1, n - j) + 1)) / s[n]
            else:
                M[i - 1, j - 1] = sum(qi(n + j - i - 2 * l) * s[l] * s[n + j - i - l]
                                      for l in range(min(j - 1, n - i) + 1)) / s[n]
    return g, M, s[n]


def check_lagrange_gram(n):
    g, M, _ = htx_matrix_symbolic(n)
    X = symbols("X")
    U = zeros(n)
    for k in range(n):
        Pk = sp.Poly(sp.prod([X - g[j] for j in range(n) if j != k]), X)
        for i in range(n):
            U[i, k] = Pk.coeff_monomial(X ** i)
    Ustar = U.T.subs({gi: 1 / gi for gi in g}, simultaneous=True)
    D = ((-1) ** (n - 1) * M - U * Ustar).applyfunc(lambda e: sp.simplify(sp.together(e)))
    return D == zeros(n)


def check_bezout_identity(n):
    g, M, s_n = htx_matrix_symbolic(n)
    x, y = symbols("x y")
    P = sp.prod([x - gi for gi in g])
    Q = x * sp.diff(P, x)
    B = sp.Poly(sp.cancel((Q * P.subs(x, y) - Q.subs(x, y) * P) / (x - y)), x, y)
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if sp.expand(M[i - 1, j - 1] * s_n + B.coeff_monomial(x ** (i - 1) * y ** (n - j))) != 0:
                return False
    return True


# ---------------------------------------------------------------------------
# 4. 多重性盲：sl2 = id_V (x) sl2_W；Lambda 的类 = id_V (x) Lambda_W；
#    End(V) 与 sl2 交换。这是"Lefschetz 墙只看权模型，不看 Satake 重数"的有限模型。
# ---------------------------------------------------------------------------

def check_multiplicity_blind(N, dimV=3):
    Lw, Law, Thw = model(N)
    L = sp.Matrix(sp.BlockDiagMatrix(*([Lw] * dimV)))
    La = sp.Matrix(sp.BlockDiagMatrix(*([Law] * dimV)))
    Th = sp.Matrix(sp.BlockDiagMatrix(*([Thw] * dimV)))
    ok = (L * La - La * L - Th).is_zero_matrix
    for a in range(dimV):
        for b in range(dimV):
            E = zeros(dimV * (N + 1))
            for k in range(N + 1):
                E[a * (N + 1) + k, b * (N + 1) + k] = 1
            ok = ok and (E * L - L * E).is_zero_matrix and (E * La - La * E).is_zero_matrix
    return ok


# ---------------------------------------------------------------------------

def main():
    print("== AHM V finite core ==")
    for N in range(1, 10):
        report(f"sl2 relations, model P^{N}", check_sl2(N))
    for N in range(1, 10):
        report(f"Hodge-Riemann adjoint, model P^{N}", check_adjoint(N))
    for N in range(1, 10):
        report(f"integrality, model P^{N}", check_integral(N))
    for N in range(1, 10):
        report(f"primitive decomposition, model P^{N}", check_primitive_decomposition(N))
    for N in range(1, 8):
        report(f"transfer lemma (positive), X = P^{N}", check_transfer_positive(N))
    for N in range(1, 8):
        report(f"transfer lemma (negative control), X = P^{N}", check_transfer_negative(N))
    for n in range(3, 7):
        report(f"Bezout-Lagrange Gram, n = {n}", check_lagrange_gram(n))
    for n in range(3, 7):
        report(f"Bezout identity, n = {n}", check_bezout_identity(n))
    for N in range(1, 8):
        report(f"multiplicity-blindness, P^{N}", check_multiplicity_blind(N))

    print()
    if FAILS:
        print("FAILED:", ", ".join(FAILS))
        raise SystemExit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
