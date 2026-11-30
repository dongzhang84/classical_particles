module

public import ChargedBH.Defs
public import ChargedBH.Data
public import ChargedBH.Matrix

/-! # L6、L7、L10 的证明 -/

@[expose] public section

namespace ChargedBH

/-- 主关系左边对数据 `d` 的作用：`(w₁ A_D) · d`。 -/
def masterLHS (M q : ℚ) (d : Fin 6 → ℚ) : ℚ := ∑ j, lmul w₁ (AD M q) j * d j

theorem L6' (M q a E : ℚ) : masterLHS M q ![-2 * a, 0, 0, 0, E, 0] = 0 ↔ M * a = q * E := by
  have e : masterLHS M q ![-2 * a, 0, 0, 0, E, 0] = -4 * M * a + 4 * q * E := by
    simp [masterLHS, L3', Fin.sum_univ_succ]; ring
  rw [e]
  constructor <;> intro h <;> linarith

theorem L7' (M q c₀₀ : ℚ) (c : Fin 3 → Fin 3 → ℚ) (a E : Fin 3 → ℚ)
    (h : ∀ i, M * a i = q * E i) (i : Fin 3) :
    2 * M * (2 * c₀₀ * a i - ∑ j, c i j * a j)
      + 4 * q * ((1 / 2) * ∑ j, c i j * E j - (1 / 2) * c₀₀ * E i)
      = 2 * q * c₀₀ * E i := by
  simp only [Fin.sum_univ_three]
  linear_combination (4 * c₀₀) * h i - 2 * c i 0 * h 0 - 2 * c i 1 * h 1 - 2 * c i 2 * h 2

theorem L10' (M q hR00 : ℚ) (dh00 dthi0 fR a E ζ ζd ζdd : Fin 3 → ℚ)
    (Rt Fs dF : Fin 3 → Fin 3 → ℚ) (h : ∀ i, M * a i = q * E i) (i : Fin 3) :
    (2 * M * (dh00 i - 2 * a i * (∑ j, a j * ζ j) - 2 * ∑ j, Rt i j * ζ j)
      - 4 * M * (dthi0 i + ζdd i)
      + 4 * q * (fR i + (∑ k, ζ k * dF i k) + ∑ j, Fs i j * ζd j)
      = 2 * q * (hR00 - 2 * ∑ j, a j * ζ j) * E i)
    ↔
    (M * ζdd i = -M * (∑ j, Rt i j * ζ j)
      + q * ((∑ k, ζ k * dF i k) + ∑ j, Fs i j * ζd j)
      + q * fR i - (1 / 2) * q * hR00 * E i - M * dthi0 i + (1 / 2) * M * dh00 i) := by
  simp only [Fin.sum_univ_three]
  constructor <;> intro H
  · linear_combination (-1 / 4) * H - (a 0 * ζ 0 + a 1 * ζ 1 + a 2 * ζ 2) * h i
  · linear_combination (-4) * H - 4 * (a 0 * ζ 0 + a 1 * ζ 1 + a 2 * ζ 2) * h i

end ChargedBH
