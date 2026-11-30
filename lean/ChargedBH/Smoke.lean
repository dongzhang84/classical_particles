module

public import Mathlib

/-! 冒烟测试：确认 `lake build` 真的在检查证明。 -/

example (M q a E : ℚ) (h : -4 * M * a + 4 * q * E = 0) : M * a = q * E := by
  linear_combination (-1 / 4 : ℚ) * h
