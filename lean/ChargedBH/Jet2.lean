module

public import Mathlib

/-!
# 模 `λ³` 的截断幂级数（二阶运动方程形式化的第 1 步）

二阶运动方程 `eq:eom2x` 是检验体 Lorentz 力方程沿 `x = λZ⁽¹⁾ + λ²Z⁽²⁾` 展开到 `λ²` 的结果。展开只用到
`λ` 的多项式运算模 `λ³`，所以在 `ℝ[λ]/(λ³)` 中计算即可：元素记为 `⟨c₀, c₁, c₂⟩`，代表
`c₀ + c₁λ + c₂λ²`，乘法截去 `λ³` 及更高次。逆度规要求 `(1 + u)⁻¹`，归一化因子要求 `√(1 + u)`，其中
`u` 的常数项为零（`λ = 0` 时度规为 `η`、粒子静止）。在这个代数中两者都是多项式：
`(1 + u)⁻¹ = 1 - u + u²`，`√(1 + u) = 1 + u/2 - u²/8`。下面证明它们满足定义式，从而展开时
不需要对 `λ` 求导。
-/

@[expose] public noncomputable section

namespace ChargedBH

/-- `c₀ + c₁λ + c₂λ²` 模 `λ³`。 -/
@[ext] structure J2 where
  c0 : ℝ
  c1 : ℝ
  c2 : ℝ

namespace J2

instance : Add J2 := ⟨fun x y => ⟨x.c0 + y.c0, x.c1 + y.c1, x.c2 + y.c2⟩⟩
instance : Neg J2 := ⟨fun x => ⟨-x.c0, -x.c1, -x.c2⟩⟩
instance : Sub J2 := ⟨fun x y => ⟨x.c0 - y.c0, x.c1 - y.c1, x.c2 - y.c2⟩⟩
/-- 截断乘法。 -/
instance : Mul J2 := ⟨fun x y => ⟨x.c0 * y.c0, x.c0 * y.c1 + x.c1 * y.c0,
  x.c0 * y.c2 + x.c1 * y.c1 + x.c2 * y.c0⟩⟩
/-- 实数作为常数项。 -/
def const (r : ℝ) : J2 := ⟨r, 0, 0⟩
instance : OfNat J2 0 := ⟨const 0⟩
instance : OfNat J2 1 := ⟨const 1⟩
/-- 实数乘法。 -/
def smul (r : ℝ) (x : J2) : J2 := ⟨r * x.c0, r * x.c1, r * x.c2⟩

@[simp] theorem add_c0 (x y : J2) : (x + y).c0 = x.c0 + y.c0 := rfl
@[simp] theorem add_c1 (x y : J2) : (x + y).c1 = x.c1 + y.c1 := rfl
@[simp] theorem add_c2 (x y : J2) : (x + y).c2 = x.c2 + y.c2 := rfl
@[simp] theorem neg_c0 (x : J2) : (-x).c0 = -x.c0 := rfl
@[simp] theorem neg_c1 (x : J2) : (-x).c1 = -x.c1 := rfl
@[simp] theorem neg_c2 (x : J2) : (-x).c2 = -x.c2 := rfl
@[simp] theorem sub_c0 (x y : J2) : (x - y).c0 = x.c0 - y.c0 := rfl
@[simp] theorem sub_c1 (x y : J2) : (x - y).c1 = x.c1 - y.c1 := rfl
@[simp] theorem sub_c2 (x y : J2) : (x - y).c2 = x.c2 - y.c2 := rfl
@[simp] theorem mul_c0 (x y : J2) : (x * y).c0 = x.c0 * y.c0 := rfl
@[simp] theorem mul_c1 (x y : J2) : (x * y).c1 = x.c0 * y.c1 + x.c1 * y.c0 := rfl
@[simp] theorem mul_c2 (x y : J2) : (x * y).c2 = x.c0 * y.c2 + x.c1 * y.c1 + x.c2 * y.c0 := rfl
@[simp] theorem const_c0 (r : ℝ) : (const r).c0 = r := rfl
@[simp] theorem const_c1 (r : ℝ) : (const r).c1 = 0 := rfl
@[simp] theorem const_c2 (r : ℝ) : (const r).c2 = 0 := rfl
@[simp] theorem one_c0 : (1 : J2).c0 = 1 := rfl
@[simp] theorem one_c1 : (1 : J2).c1 = 0 := rfl
@[simp] theorem one_c2 : (1 : J2).c2 = 0 := rfl
@[simp] theorem zero_c0 : (0 : J2).c0 = 0 := rfl
@[simp] theorem zero_c1 : (0 : J2).c1 = 0 := rfl
@[simp] theorem zero_c2 : (0 : J2).c2 = 0 := rfl
@[simp] theorem smul_c0 (r : ℝ) (x : J2) : (smul r x).c0 = r * x.c0 := rfl
@[simp] theorem smul_c1 (r : ℝ) (x : J2) : (smul r x).c1 = r * x.c1 := rfl
@[simp] theorem smul_c2 (r : ℝ) (x : J2) : (smul r x).c2 = r * x.c2 := rfl

/-- 截断乘法交换。 -/
theorem mul_comm' (x y : J2) : x * y = y * x := by ext <;> simp <;> ring

/-- 截断乘法结合（模 `λ³` 的截断与先乘后截一致）。 -/
theorem mul_assoc' (x y z : J2) : x * y * z = x * (y * z) := by ext <;> simp <;> ring

/-- 分配律。 -/
theorem mul_add' (x y z : J2) : x * (y + z) = x * y + x * z := by ext <;> simp <;> ring

/-- 常数项为零的元素是幂零的：`u³ = 0`。 -/
theorem cube_zero (u : J2) (h : u.c0 = 0) : u * u * u = 0 := by ext <;> simp [h]

/-- 逆度规所用的倒数：常数项为零时 `(1 + u)(1 - u + u²) = 1`。 -/
theorem inv_one_add (u : J2) (h : u.c0 = 0) : (1 + u) * (1 - u + u * u) = 1 := by
  ext <;> simp [h]

/-- 归一化因子所用的平方根：常数项为零时 `(1 + u/2 - u²/8)² = 1 + u`。 -/
theorem sqrt_one_add (u : J2) (h : u.c0 = 0) :
    (1 + smul (1 / 2) u - smul (1 / 8) (u * u)) * (1 + smul (1 / 2) u - smul (1 / 8) (u * u))
      = 1 + u := by
  ext <;> simp [h] <;> ring

/-- 平方根唯一（取常数项为 `1` 的那一支）：若 `s² = 1 + u` 且 `s.c0 = 1`，则 `s` 就是上式。 -/
theorem sqrt_unique (u s : J2) (h : u.c0 = 0) (hs0 : s.c0 = 1) (hs : s * s = 1 + u) :
    s = 1 + smul (1 / 2) u - smul (1 / 8) (u * u) := by
  have h1 : s.c0 * s.c1 + s.c1 * s.c0 = u.c1 := by
    simpa using congrArg J2.c1 hs
  have h2 : s.c0 * s.c2 + s.c1 * s.c1 + s.c2 * s.c0 = u.c2 := by
    simpa using congrArg J2.c2 hs
  rw [hs0] at h1 h2
  have hc1 : s.c1 = u.c1 / 2 := by linarith
  rw [hc1] at h2
  ext <;> simp [hs0, h]
  · linarith
  · linarith

end J2

end ChargedBH
