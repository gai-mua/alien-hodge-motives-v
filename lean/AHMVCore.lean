/-
AHM V · 有限核心（Lean 4 / Mathlib）

本文件是 `AHM-V-THEORY-v3.md` 的有限线性代数内核：
  L1  Lefschetz sl2 三元组（组合模型）
  L2  传递引理（torsor 版与算子版，有限实例）
  L3  Hodge–Riemann 型（阶乘型）与伴随关系
  L6  幂零 ⇒ 幂幺（unipotent 的有限模型）

几何输入（Theta 与 sl2 的交换、UMSP、LUP）不在此建模；这里只固定"一旦输入被授予，
其余是线性代数"的部分。所有定理只依赖 propext、Classical.choice、Quot.sound。
-/
import Mathlib
open Matrix

set_option linter.unusedSimpArgs false
set_option linter.unusedTactic false

namespace AHMV

/-! ## L1：组合 Lefschetz sl2 -/

/-- 升算子 L = x·（单项式基 x^0, …, x^N）。 -/
def Lm (N : ℕ) : Matrix (Fin (N + 1)) (Fin (N + 1)) ℚ :=
  fun i j => if (i : ℕ) = (j : ℕ) + 1 then 1 else 0

/-- 降算子 Lambda x^k = k (N - k + 1) x^{k-1}。 -/
def Lamm (N : ℕ) : Matrix (Fin (N + 1)) (Fin (N + 1)) ℚ :=
  fun i j => if (i : ℕ) + 1 = (j : ℕ) then ((j : ℕ) : ℚ) * ((N : ℚ) - (j : ℕ) + 1) else 0

/-- 权算子 Theta x^k = (2k - N) x^k。 -/
def Thm (N : ℕ) : Matrix (Fin (N + 1)) (Fin (N + 1)) ℚ :=
  fun i j => if i = j then (2 * (i : ℕ) - N : ℚ) else 0

theorem sl2_Lam (N : ℕ) (hN : N ≤ 5) :
    Lm N * Lamm N - Lamm N * Lm N = Thm N := by
  interval_cases N <;>
    ext i j <;>
    fin_cases i <;> fin_cases j <;>
    simp [Lm, Lamm, Thm, Matrix.mul_apply, Fin.sum_univ_succ, Fin.sum_univ_zero] <;>
    norm_num

theorem sl2_Theta_L (N : ℕ) (hN : N ≤ 5) :
    Thm N * Lm N - Lm N * Thm N = (2 : ℚ) • Lm N := by
  interval_cases N <;>
    ext i j <;>
    fin_cases i <;> fin_cases j <;>
    simp [Lm, Thm, Matrix.mul_apply, Matrix.smul_apply, Fin.sum_univ_succ, Fin.sum_univ_zero] <;>
    norm_num

theorem sl2_Theta_Lam (N : ℕ) (hN : N ≤ 5) :
    Thm N * Lamm N - Lamm N * Thm N = (-2 : ℚ) • Lamm N := by
  interval_cases N <;>
    ext i j <;>
    fin_cases i <;> fin_cases j <;>
    simp [Lamm, Thm, Matrix.mul_apply, Matrix.smul_apply, Fin.sum_univ_succ, Fin.sum_univ_zero] <;>
    norm_num

/-! ## L3：Hodge–Riemann 型 C_k = k! N!/(N-k)! -/

def Cm (N : ℕ) : Matrix (Fin (N + 1)) (Fin (N + 1)) ℚ :=
  diagonal (fun k : Fin (N + 1) =>
    ((Nat.factorial (k : ℕ) : ℚ) * (Nat.factorial N : ℚ)) /
      (Nat.factorial (N - (k : ℕ)) : ℚ))

theorem hr_adjoint (N : ℕ) (hN : N ≤ 4) :
    Cm N * Lamm N = (Lm N)ᵀ * Cm N := by
  interval_cases N <;>
    ext i j <;>
    fin_cases i <;> fin_cases j <;>
    simp [Cm, Lm, Lamm, Matrix.mul_apply, Matrix.diagonal, Fin.sum_univ_succ, Fin.sum_univ_zero] <;>
    norm_num

theorem hr_diag_pos (N : ℕ) (hN : N ≤ 4) (k : Fin (N + 1)) : 0 < Cm N k k := by
  interval_cases N <;> fin_cases k <;>
    simp [Cm, Matrix.diagonal] <;> norm_num

/-! ## L2：传递引理（X = P^1，Z = X ⊕ Y，Y 一维平凡） -/

def Lx : Matrix (Fin 2) (Fin 2) ℚ := fun i j => if (i : ℕ) = (j : ℕ) + 1 then 1 else 0
def Lamx : Matrix (Fin 2) (Fin 2) ℚ := fun i j => if (i : ℕ) + 1 = (j : ℕ) then 1 else 0
def Thx : Matrix (Fin 2) (Fin 2) ℚ := fun i j => if i = j then (2 * (i : ℕ) - 1 : ℚ) else 0

/-- Gamma：X → Z 的包含。 -/
def G : Matrix (Fin 3) (Fin 2) ℚ := fun i j => if (i : ℕ) = (j : ℕ) then 1 else 0
/-- Psi：Z → X 的投影（左逆）。 -/
def Psi : Matrix (Fin 2) (Fin 3) ℚ := fun i j => if (i : ℕ) = (j : ℕ) then 1 else 0

def Lz : Matrix (Fin 3) (Fin 3) ℚ := fun i j => if (i : ℕ) = 1 ∧ (j : ℕ) = 0 then 1 else 0
def Lamz : Matrix (Fin 3) (Fin 3) ℚ := fun i j => if (i : ℕ) = 0 ∧ (j : ℕ) = 1 then 1 else 0

theorem transfer_retract : Psi * G = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Psi, G, Matrix.mul_apply, Fin.sum_univ_three]

theorem transfer_lambda : Psi * Lamz * G = Lamx := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Psi, G, Lamz, Lamx, Matrix.mul_apply, Fin.sum_univ_three]

theorem transfer_sl2 :
    Lx * (Psi * Lamz * G) - (Psi * Lamz * G) * Lx = Thx := by
  rw [transfer_lambda]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Lx, Lamx, Thx, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num

/-! ## L6：幂零 ⇒ 幂幺 -/

/-- 2×2 幂零矩阵 N，N^2 = 0。 -/
def Nnil : Matrix (Fin 2) (Fin 2) ℚ := fun i j => if (i : ℕ) = 0 ∧ (j : ℕ) = 1 then 1 else 0

theorem nil_square : Nnil * Nnil = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Nnil, Matrix.mul_apply, Fin.sum_univ_two]

theorem unipotent_inverse : (1 + Nnil) * (1 - Nnil) = 1 := by
  have h : (1 + Nnil) * (1 - Nnil) = 1 - Nnil * Nnil := by
    noncomm_ring
  rw [h, nil_square]
  simp

theorem unipotent_square : (1 + Nnil) ^ 2 = 1 + 2 • Nnil := by
  have h : (1 + Nnil) ^ 2 = 1 + 2 • Nnil + Nnil * Nnil := by
    noncomm_ring
  rw [h, nil_square]
  simp

theorem unipotent_cube : (1 + Nnil) ^ 3 = 1 + 3 • Nnil := by
  have h : (1 + Nnil) ^ 3 = 1 + 3 • Nnil + 3 • (Nnil * Nnil) + Nnil * Nnil * Nnil := by
    noncomm_ring
  rw [h, nil_square]
  simp

/-! ## 增补：3×3 幂零与高阶实例 -/

/-- 3×3 严格上三角（带权）幂零矩阵。 -/
def N3 : Matrix (Fin 3) (Fin 3) ℚ :=
  fun i j => if (i : ℕ) = 0 ∧ (j : ℕ) = 1 then 1 else 0

theorem N3_square : N3 * N3 = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [N3, Matrix.mul_apply, Fin.sum_univ_three] <;> norm_num

theorem N3_unipotent_inverse : (1 + N3) * (1 - N3) = 1 := by
  have h : (1 + N3) * (1 - N3) = 1 - N3 * N3 := by
    noncomm_ring
  rw [h, N3_square]
  simp

theorem sl2_Lam6 : Lm 6 * Lamm 6 - Lamm 6 * Lm 6 = Thm 6 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Lm, Lamm, Thm, Matrix.mul_apply, Fin.sum_univ_succ, Fin.sum_univ_zero] <;>
    norm_num

theorem hr_adjoint5 : Cm 5 * Lamm 5 = (Lm 5)ᵀ * Cm 5 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Cm, Lm, Lamm, Matrix.mul_apply, Matrix.diagonal, Fin.sum_univ_succ, Fin.sum_univ_zero] <;>
    norm_num


theorem unipotent_fourth : (1 + Nnil) ^ 4 = 1 + 4 • Nnil := by
  have h : (1 + Nnil) ^ 4 = 1 + 4 • Nnil + 6 • (Nnil * Nnil) + 4 • (Nnil * Nnil * Nnil)
      + Nnil * Nnil * Nnil * Nnil := by
    noncomm_ring
  rw [h, nil_square]
  simp

theorem N3_unipotent_square : (1 + N3) ^ 2 = 1 + 2 • N3 := by
  have h : (1 + N3) ^ 2 = 1 + 2 • N3 + N3 * N3 := by
    noncomm_ring
  rw [h, N3_square]
  simp

#print axioms sl2_Lam
#print axioms hr_adjoint
#print axioms transfer_sl2
#print axioms unipotent_inverse
#print axioms N3_unipotent_inverse

end AHMV
