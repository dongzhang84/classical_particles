module

public import Mathlib

/-!
# 一阶运动方程的规范协变（§4.6）

`eq:eom1` 对 `(ζ, h, f)` 是线性的，所以在远区规范变换下协变，等价于规范模式
`δζⁱ = -ξⁱ(t, 0)`、`δh = 𝓛_ξg`、`δf = 𝓛_ξF` 满足齐次方程。这里在世界线上一点用 jet 证明这件事：
`ξ`、背景度规 `g`、背景场强 `F` 及其所需的一、二阶导数都作为数组给出（指标 `0` 为时间，
`1, 2, 3` 为空间），李导数与它的导数按 Leibniz 公式写成定义，背景取加速 Fermi 坐标在 `γ` 上的值
（`eq:fermiacc`、`eq:Abg`）。所需的只有零阶方程 `Ma = qE`、它的时间导数 `Mȧ = qĖ`、
以及 `ξ` 的混合偏导可交换。
-/

@[expose] public noncomputable section
open Finset

namespace ChargedBH.GaugeCov

/-- 度规的李导数 `(𝓛_ξg)_{μν} = ξ^ρ∂_ρg_{μν} + g_{ρν}∂_μξ^ρ + g_{μρ}∂_νξ^ρ`（`dξ ν ρ = ∂_νξ^ρ`）。 -/
def Lg (ξ : Fin 4 → ℝ) (dξ : Fin 4 → Fin 4 → ℝ) (g : Fin 4 → Fin 4 → ℝ)
    (dg : Fin 4 → Fin 4 → Fin 4 → ℝ) (μ ν : Fin 4) : ℝ :=
  ∑ ρ, (ξ ρ * dg ρ μ ν + g ρ ν * dξ μ ρ + g μ ρ * dξ ν ρ)

/-- `∂_σ(𝓛_ξg)_{μν}`，由 Leibniz 公式（`ddξ σ ν ρ = ∂_σ∂_νξ^ρ`，`ddg σ ρ μ ν = ∂_σ∂_ρg_{μν}`）。 -/
def dLg (ξ : Fin 4 → ℝ) (dξ : Fin 4 → Fin 4 → ℝ) (ddξ : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (g : Fin 4 → Fin 4 → ℝ) (dg : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (ddg : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ) (σ μ ν : Fin 4) : ℝ :=
  ∑ ρ, (dξ σ ρ * dg ρ μ ν + ξ ρ * ddg σ ρ μ ν + dg σ ρ ν * dξ μ ρ + g ρ ν * ddξ σ μ ρ
        + dg σ μ ρ * dξ ν ρ + g μ ρ * ddξ σ ν ρ)

/-- 场强的李导数 `(𝓛_ξF)_{μν} = ξ^ρ∂_ρF_{μν} + F_{ρν}∂_μξ^ρ + F_{μρ}∂_νξ^ρ`。 -/
def LF (ξ : Fin 4 → ℝ) (dξ : Fin 4 → Fin 4 → ℝ) (F : Fin 4 → Fin 4 → ℝ)
    (dF : Fin 4 → Fin 4 → Fin 4 → ℝ) (μ ν : Fin 4) : ℝ :=
  ∑ ρ, (ξ ρ * dF ρ μ ν + F ρ ν * dξ μ ρ + F μ ρ * dξ ν ρ)

/-- `eq:eom1` 的右边减左边（齐次部分，`i` 为空间指标 `0, 1, 2`）：
`-Mζ̈ᵢ - MR_{0i0j}ζʲ + q(ζᵏ∂ₖF_{i0} + F_{ij}ζ̇ʲ) + qf_{i0} - ½qh₀₀Eᵢ - Mh_{i0,0} + ½Mh_{00,i}`。 -/
def eomRes (M q : ℝ) (E : Fin 3 → ℝ) (R dE Fs : Fin 3 → Fin 3 → ℝ)
    (ζ ζd ζdd f dh dh00 : Fin 3 → ℝ) (h00 : ℝ) (i : Fin 3) : ℝ :=
  -M * ζdd i - M * ∑ j, R i j * ζ j + q * (∑ k, dE i k * ζ k + ∑ j, Fs i j * ζd j)
    + q * f i - q * h00 * E i / 2 - M * dh i + M * dh00 i / 2

/-- 规范协变：规范模式满足 `eq:eom1` 的齐次方程。背景（加速 Fermi 坐标在 `γ` 上）：`g = η`；
`∂ᵢg₀₀ = -2aᵢ`，其余一阶导数为零；`∂ᵢ∂ₜg₀₀ = -2ȧᵢ`，`∂ᵢ∂ₖg₀₀ = -2aᵢaₖ - 2R_{0i0k}`，
`∂ₜ∂_ρg_{i0} = 0`（`g₀ᵢ = O(x²)`）；`F_{i0} = Eᵢ`、`F_{ij}`，`∂ₜF_{i0} = Ėᵢ`，`∂ₖF_{i0} = dE i k`。
空间指标 `i : Fin 3` 对应四维指标 `i.succ`。 -/
theorem gauge_cov (M q : ℝ) (a ad E Ed : Fin 3 → ℝ) (R dE Fs : Fin 3 → Fin 3 → ℝ)
    (ξ : Fin 4 → ℝ) (dξ : Fin 4 → Fin 4 → ℝ) (ddξ : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (g : Fin 4 → Fin 4 → ℝ) (dg : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (ddg : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ) (F : Fin 4 → Fin 4 → ℝ)
    (dF : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (hz : ∀ i, M * a i = q * E i) (hzd : ∀ i, M * ad i = q * Ed i)
    (hsym : ∀ σ ν ρ, ddξ σ ν ρ = ddξ ν σ ρ)
    (hg00 : g 0 0 = -1) (hg0i : ∀ i : Fin 3, g 0 i.succ = 0) (hgi0 : ∀ i : Fin 3, g i.succ 0 = 0)
    (hgij : ∀ i j : Fin 3, g i.succ j.succ = if i = j then 1 else 0)
    (hdg0 : ∀ μ ν, dg 0 μ ν = 0) (hdgk00 : ∀ k : Fin 3, dg k.succ 0 0 = -2 * a k)
    (hdgk0j : ∀ k j : Fin 3, dg k.succ 0 j.succ = 0) (hdgkj : ∀
    (k j : Fin 3) ν, dg k.succ j.succ ν = 0)
    (hddg1' : ∀ i : Fin 3, ddg i.succ 0 0 0 = -2 * ad i)
    (hddg2 : ∀ i k : Fin 3, ddg i.succ k.succ 0 0 = -2 * a i * a k - 2 * R i k)
    (hddg3 : ∀ (ρ : Fin 4) (i : Fin 3), ddg 0 ρ i.succ 0 = 0)
    (hF00 : F 0 0 = 0) (hFi0 : ∀ i : Fin 3, F i.succ 0 = E i)
    (hFij : ∀ i j : Fin 3, F i.succ j.succ = Fs i j)
    (hdF0 : ∀ i : Fin 3, dF 0 i.succ 0 = Ed i)
    (hdFk : ∀ i k : Fin 3, dF k.succ i.succ 0 = dE i k)
    (i : Fin 3) :
    eomRes M q E R dE Fs (fun j => -ξ j.succ) (fun j => -dξ 0 j.succ) (fun j => -ddξ 0 0 j.succ)
      (fun j => LF ξ dξ F dF j.succ 0) (fun j => dLg ξ dξ ddξ g dg ddg 0 j.succ 0)
      (fun j => dLg ξ dξ ddξ g dg ddg j.succ 0 0) (Lg ξ dξ g dg 0 0) i = 0 := by
  unfold eomRes LF dLg Lg
  simp only [Fin.sum_univ_succ (n := 3), hg00, hg0i, hgi0, hgij, hdg0, hdgk00, hdgk0j, hdgkj,
    hddg1', hddg2, hddg3, hF00, hFi0, hFij, hdF0, hdFk]
  simp only [Fin.sum_univ_three]
  have hs := hsym 0 i.succ 0
  linear_combination (norm := skip) (-ξ 0) * hzd i - dξ i.succ (Fin.succ 0) * hz 0
    - dξ i.succ (Fin.succ 1) * hz 1 - dξ i.succ (Fin.succ 2) * hz 2
    - 2 * dξ 0 0 * hz i
    - (a 0 * ξ (Fin.succ 0) + a 1 * ξ (Fin.succ 1) + a 2 * ξ (Fin.succ 2)) * hz i + M * hs
  fin_cases i <;> simp <;> ring


/-- 把 `eq:eom1` 中耦合项 `-½qh₀₀Eᵢ` 的系数换成 `c`。 -/
def eomResC (c M q : ℝ) (E : Fin 3 → ℝ) (R dE Fs : Fin 3 → Fin 3 → ℝ)
    (ζ ζd ζdd f dh dh00 : Fin 3 → ℝ) (h00 : ℝ) (i : Fin 3) : ℝ :=
  -M * ζdd i - M * ∑ j, R i j * ζ j + q * (∑ k, dE i k * ζ k + ∑ j, Fs i j * ζd j)
    + q * f i + c * q * h00 * E i - M * dh i + M * dh00 i / 2

/-- 系数由规范协变定出：换成 `c` 以后，同一个规范模式的残差是 `(c + ½) q Eᵢ (𝓛_ξg)₀₀`，而在 Fermi
背景上 `(𝓛_ξg)₀₀ = -2a·ξ - 2∂ₜξ⁰` 对一般的 `ξ` 不为零。所以 `qEᵢ ≠ 0` 时只有 `c = -½` 协变
（如 `c = -⅓` 不协变）。 -/
theorem gauge_cov_coeff (c M q : ℝ) (a E : Fin 3 → ℝ) (R dE Fs : Fin 3 → Fin 3 → ℝ)
    (ξ : Fin 4 → ℝ) (dξ : Fin 4 → Fin 4 → ℝ) (ddξ : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (g : Fin 4 → Fin 4 → ℝ) (dg : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (ddg : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ) (F : Fin 4 → Fin 4 → ℝ)
    (dF : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (hg00 : g 0 0 = -1) (hg0i : ∀ i : Fin 3, g 0 i.succ = 0) (hgi0 : ∀ i : Fin 3, g i.succ 0 = 0)
    (hdg0 : ∀ μ ν, dg 0 μ ν = 0) (hdgk00 : ∀ k : Fin 3, dg k.succ 0 0 = -2 * a k)
    (i : Fin 3) :
    eomResC c M q E R dE Fs (fun j => -ξ j.succ) (fun j => -dξ 0 j.succ)
        (fun j => -ddξ 0 0 j.succ) (fun j => LF ξ dξ F dF j.succ 0)
        (fun j => dLg ξ dξ ddξ g dg ddg 0 j.succ 0) (fun j => dLg ξ dξ ddξ g dg ddg j.succ 0 0)
        (Lg ξ dξ g dg 0 0) i
      = eomRes M q E R dE Fs (fun j => -ξ j.succ) (fun j => -dξ 0 j.succ)
          (fun j => -ddξ 0 0 j.succ) (fun j => LF ξ dξ F dF j.succ 0)
          (fun j => dLg ξ dξ ddξ g dg ddg 0 j.succ 0) (fun j => dLg ξ dξ ddξ g dg ddg j.succ 0 0)
          (Lg ξ dξ g dg 0 0) i
        + (c + 1 / 2) * q * E i * (Lg ξ dξ g dg 0 0) ∧
    Lg ξ dξ g dg 0 0 = -2 * (a 0 * ξ 1 + a 1 * ξ 2 + a 2 * ξ 3) - 2 * dξ 0 0 := by
  constructor
  · unfold eomResC eomRes; ring
  · unfold Lg
    simp only [Fin.sum_univ_succ (n := 3), hg00, hg0i, hgi0, hdg0, hdgk00, Fin.sum_univ_three]
    simp
    ring


/-! ## 式 `eq:ck2C`：与 Gralla 正则场定义之差 -/

/-- 一形式的李导数的导数 `∂_σ(𝓛_ξA)_ν = ∂_σξ^ρ∂_ρA_ν + ξ^ρ∂_σ∂_ρA_ν + ∂_σA_ρ∂_νξ^ρ + A_ρ∂_σ∂_νξ^ρ`。 -/
def dLA (ξ : Fin 4 → ℝ) (dξ : Fin 4 → Fin 4 → ℝ) (ddξ : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (A : Fin 4 → ℝ) (dA : Fin 4 → Fin 4 → ℝ) (ddA : Fin 4 → Fin 4 → Fin 4 → ℝ) (σ ν : Fin 4) : ℝ :=
  ∑ ρ, (dξ σ ρ * dA ρ ν + ξ ρ * ddA σ ρ ν + dA σ ρ * dξ ν ρ + A ρ * ddξ σ ν ρ)

/-- 式 `eq:ck2C`：两种正则场定义之差 `δj = -𝓛_ξh^H`、`δA = -𝓛_ξA^H` 进入二阶扰动 Lorentz 方程
`½∂ᵢδj₀₀ - ∂₀δj₀ᵢ - ½a₀ᵢδj₀₀ + (q/M)δF_{i0}`（在 `γ` 上），结果只依赖 `ξ` 在 `γ` 上的值 `Zᵏ = ξᵏ`
与 `Ż = ∂ₜξ`，所有更高的导数都消去：
`δE_{ik}Zᵏ + a₁ᵢŻ⁰ - a₀ᵢ(a₁·Z) - (q/M)[ZᵏG_{ik} + F^H_{ik}Żᵏ]`。
一阶 H 场（P 规范，在 `γ` 附近）：`h^H₀₀ = -2a₁·x - δE_{kl}xᵏxˡ`，`h^H` 的其余分量为 `O(x²)`（且不依赖
时间到所需阶），`A^H₀ = f·x + ½G_{kl}xᵏxˡ`，`A^Hᵢ` 对 `x` 线性、不依赖时间（`Ab k i = ∂ₖA^Hᵢ`），
`Ma₁ = qf`。`ξ` 的各阶导数任意。 -/
theorem gralla_diff (M q : ℝ) (hM : M ≠ 0) (a0 a1 a1d f fd : Fin 3 → ℝ)
    (dE G Ab : Fin 3 → Fin 3 → ℝ)
    (ξ : Fin 4 → ℝ) (dξ : Fin 4 → Fin 4 → ℝ) (ddξ : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (h : Fin 4 → Fin 4 → ℝ) (dh : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (ddh : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ)
    (A : Fin 4 → ℝ) (dA : Fin 4 → Fin 4 → ℝ) (ddA : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (hz : ∀ k, M * a1 k = q * f k) (hzd : ∀ k, M * a1d k = q * fd k)
    (hh : ∀ μ ν, h μ ν = 0)
    (hdh0 : ∀ μ ν, dh 0 μ ν = 0) (hdhk00 : ∀ k : Fin 3, dh k.succ 0 0 = -2 * a1 k)
    (hdhk0j : ∀ k j : Fin 3, dh k.succ 0 j.succ = 0)
    (hdhkj : ∀ (k j : Fin 3) ν, dh k.succ j.succ ν = 0)
    (hddh1 : ∀ i : Fin 3, ddh i.succ 0 0 0 = -2 * a1d i)
    (hddh2 : ∀ i k : Fin 3, ddh i.succ k.succ 0 0 = -2 * dE i k)
    (hddh3 : ∀ (ρ : Fin 4) (i : Fin 3), ddh 0 ρ 0 i.succ = 0)
    (hA : ∀ ν, A ν = 0) (hdA0 : ∀ ν, dA 0 ν = 0) (hdAk0 : ∀ k : Fin 3, dA k.succ 0 = f k)
    (hdAkj : ∀ k j : Fin 3, dA k.succ j.succ = Ab k j)
    (hddA1 : ∀ i : Fin 3, ddA i.succ 0 0 = fd i)
    (hddA2 : ∀ i k : Fin 3, ddA i.succ k.succ 0 = G i k)
    (hddA3 : ∀ (ρ : Fin 4) (i : Fin 3), ddA 0 ρ i.succ = 0)
    (i : Fin 3) :
    -(1 / 2) * dLg ξ dξ ddξ h dh ddh i.succ 0 0 + dLg ξ dξ ddξ h dh ddh 0 0 i.succ
        + (1 / 2) * a0 i * Lg ξ dξ h dh 0 0
        - q / M * (dLA ξ dξ ddξ A dA ddA i.succ 0 - dLA ξ dξ ddξ A dA ddA 0 i.succ)
      = ∑ k, dE i k * ξ k.succ + a1 i * dξ 0 0 - a0 i * ∑ k, a1 k * ξ k.succ
        - q / M * (∑ k, ξ k.succ * G i k + ∑ k, (Ab i k - Ab k i) * dξ 0 k.succ) := by
  unfold dLg Lg dLA
  simp only [Fin.sum_univ_succ (n := 3), hh, hdh0, hdhk00, hdhk0j, hdhkj, hddh1, hddh2, hddh3, hA,
    hdA0, hdAk0, hdAkj, hddA1, hddA2, hddA3]
  simp only [Fin.sum_univ_three]
  field_simp
  linear_combination (norm := skip)
    2 * (dξ i.succ (Fin.succ 0) + (if i = 0 then dξ 0 0 else 0)) * hz 0
    + 2 * (dξ i.succ (Fin.succ 1) + (if i = 1 then dξ 0 0 else 0)) * hz 1
    + 2 * (dξ i.succ (Fin.succ 2) + (if i = 2 then dξ 0 0 else 0)) * hz 2 + 2 * ξ 0 * hzd i
  fin_cases i <;> simp <;> ring

end ChargedBH.GaugeCov
