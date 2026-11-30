module

public import Mathlib

/-!
# S12 的证书（由 `lean_gen_s12.py` 生成，勿手改）

方程取自盲算第二轮的三阶双线性方程组 `blind3_V4_m3_eqs.txt`（第 1, 7, 59, 61, 63 行）。
这五条方程里没有背景场与一阶数据的乘积（`Exb`、`Bxf` 等源变量），它们的线性组合给出
`a₂` 的运动条件。所以 `a₂` 条件可以不经过任何含双线性源的方程得到。
-/

@[expose] public section

set_option linter.style.longLine false  -- 生成文件
set_option linter.style.whitespace false  -- 方程照原文件的写法

namespace ChargedBH

theorem S12' (M q A_1_2_x A_3_0_x D_1_2_x D_2_1_x D_3_0_x E2_x E_1_2_x E_2_1_x F_1_2_x F_2_1_x F_3_0_x a2_x : ℚ)
    (h0 : -(2*A_1_2_x) = 0)
    (h6 : 2*D_1_2_x-2*F_1_2_x = 0)
    (h58 : -(((E_1_2_x+A_1_2_x)*q^2-8*E2_x*q+(-(6*F_1_2_x)-E_1_2_x-6*D_1_2_x-3*A_1_2_x)*M^2+(4*F_2_1_x+4*D_2_1_x)*M-2*F_3_0_x-2*D_3_0_x+2*A_3_0_x)/4) = 0)
    (h60 : -(((F_1_2_x-D_1_2_x+2*A_1_2_x)*q^2+4*E2_x*q+6*M*a2_x+(3*F_1_2_x+2*E_1_2_x-3*D_1_2_x-2*A_1_2_x)*M^2+(-F_2_1_x-E_2_1_x+D_2_1_x)*M-2*A_3_0_x)/2) = 0)
    (h62 : ((3*F_1_2_x-E_1_2_x+5*D_1_2_x-2*A_1_2_x)*q^2+8*E2_x*q+12*M*a2_x+(19*F_1_2_x-3*E_1_2_x+33*D_1_2_x)*M^2+(-(18*F_2_1_x)+2*E_2_1_x-22*D_2_1_x)*M+10*F_3_0_x+10*D_3_0_x-6*A_3_0_x)/4 = 0) :
    M * a2_x - q * E2_x + (q^2 - M^2) / 6 * (E_1_2_x + 2 * F_1_2_x) = 0 := by
  linear_combination ((-19*M^2 + 7*q^2)/48) * h0 + (-((q - M)*(M + q))/16) * h6 + (-5/6) * h58 + (-1/6) * h60 + (1/6) * h62

end ChargedBH
