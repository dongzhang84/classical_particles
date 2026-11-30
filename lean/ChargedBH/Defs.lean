module

public import Mathlib

/-! 记号：行向量左乘与矩阵右乘列向量（有限求和）。 -/

@[expose] public section

namespace ChargedBH

/-- 行向量左乘：`(w B)_j = ∑ᵢ wᵢ Bᵢⱼ`。 -/
def lmul {m n : ℕ} (w : Fin m → ℚ) (B : Fin m → Fin n → ℚ) : Fin n → ℚ :=
  fun j => ∑ i, w i * B i j

/-- 矩阵右乘列向量：`(B v)_i = ∑ⱼ Bᵢⱼ vⱼ`。 -/
def rmul {m n : ℕ} (B : Fin m → Fin n → ℚ) (v : Fin n → ℚ) : Fin m → ℚ :=
  fun i => ∑ j, B i j * v j

end ChargedBH
