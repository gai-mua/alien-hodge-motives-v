#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AHM V · 亏量与 kappa 的 mu2 分量同奇偶（P3 的数值部分）。

对 HTX 的 n = 3..6、k = 0..floor(n/2)：
  - 构造 k 对离开单位圆的 Satake 参数（gamma, 1/conj(gamma)），其余在圆上；
  - 计算 HTX 交矩阵 M 的符号差，期望 (n-k, k)（AHM II 的亏量公式）；
  - 独立地由 sigma: gamma -> 1/conj(gamma) 数 2-循环，期望 k；
  - 检查 k mod 2 = 负惯性指数 mod 2 = det 的符号。

运行：python -B deficit_parity.py
"""
import numpy as np

rng = np.random.default_rng(20261204)
TOL = 1e-9


def esym(g):
    n = len(g)
    s = np.zeros(n + 1, dtype=complex)
    s[0] = 1.0
    for x in g:
        for k in range(n, 0, -1):
            s[k] = s[k] + s[k - 1] * x
    return s


def qint(r):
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


def make_gammas(n, k):
    g = []
    for _ in range(k):
        theta = rng.uniform(0, 2 * np.pi)
        r = rng.uniform(1.2, 2.5)
        u = r * np.exp(1j * theta)
        g.append(u)
        g.append(1.0 / np.conj(u))
    while len(g) < n:
        g.append(np.exp(1j * rng.uniform(0, 2 * np.pi)))
    rng.shuffle(g)
    return np.array(g)


def sigma_two_cycles(g):
    """count 2-cycles of sigma(gamma)=1/conj(gamma) among the multiset."""
    n = len(g)
    used = [False] * n
    pairs = 0
    for i in range(n):
        if used[i]:
            continue
        target = 1.0 / np.conj(g[i])
        j = int(np.argmin(np.abs(g - target)))
        if j != i and abs(g[j] - target) < 1e-7:
            used[i] = used[j] = True
            pairs += 1
        else:
            used[i] = True
    return pairs


def signature(H):
    ev = np.linalg.eigvalsh((H + H.conj().T) / 2)
    pos = int((ev > TOL).sum())
    neg = int((ev < -TOL).sum())
    return pos, neg


def main():
    print("== AHM V · deficit parity (HTX model) ==")
    ok = True
    for n in (3, 4, 5, 6):
        for k in range(0, n // 2 + 1):
            g = make_gammas(n, k)
            M = htx_matrix(g)
            H = (-1) ** (n - 1) * M
            pos, neg = signature(H)
            k_sigma = sigma_two_cycles(g)
            expected = (n - k, k)
            det = np.linalg.det(H)
            det_real = abs(det.imag) < 1e-6
            det_sign = 1 if np.real(det) > 0 else -1
            parity_ok = (k % 2) == (neg % 2) == (0 if det_sign > 0 else 1)
            good = (pos, neg) == expected and k_sigma == k and det_real and parity_ok
            ok = ok and good
            print(f"  n={n} k={k}  signature={pos,neg} expected={expected}  "
                  f"2-cycles={k_sigma}  det sign={det_sign}  parity={parity_ok}  "
                  f"{'PASS' if good else 'FAIL'}")
    print()
    if not ok:
        raise SystemExit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
