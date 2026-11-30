"""Generate ChargedBH/CrossCert.lean: the S12 certificate.

Input: ../derivations/p1/code/blind3_V4_m3_eqs.txt (the blind round-2 bilinear third-order
equations, Maxima syntax).  The multipliers below were found by solving a linear system in
SymPy (script in the CHANGELOG entry); Lean only checks the resulting identity.
Run: python3 lean_gen_s12.py"""
import pathlib, re
SRC = pathlib.Path(__file__).parent / '../derivations/p1/code/blind3_V4_m3_eqs.txt'
lines = [l.strip() for l in open(SRC) if l.strip()]
# certificate: equation index (0-based, line order of the file) -> multiplier
LAM = {0: '(-19*M^2 + 7*q^2)/48', 6: '-((q - M)*(M + q))/16', 58: '-5/6', 60: '-1/6', 62: '1/6'}
def lean(e):
    e = e.split('=')[0].strip()
    assert re.fullmatch(r"[A-Za-z0-9_+\-*/^() ]+", e), e
    return e
used = sorted(LAM)
names = sorted({n for i in used for n in re.findall(r'[A-Za-z][A-Za-z0-9_]*', lean(lines[i])) if n not in ('M', 'q')})
hyp = '\n'.join(f'    (h{i} : {lean(lines[i])} = 0)' for i in used)
lc = ' + '.join(f'({LAM[i]}) * h{i}' for i in used)
out = f'''module

public import Mathlib

/-!
# S12 的证书（由 `lean_gen_s12.py` 生成，勿手改）

方程取自盲算第二轮的三阶双线性方程组 `blind3_V4_m3_eqs.txt`（第 {", ".join(str(i+1) for i in used)} 行）。
这五条方程里没有背景场与一阶数据的乘积（`Exb`、`Bxf` 等源变量），它们的线性组合给出
`a₂` 的运动条件。所以 `a₂` 条件可以不经过任何含双线性源的方程得到。
-/

@[expose] public section

set_option linter.style.longLine false  -- 生成文件
set_option linter.style.whitespace false  -- 方程照原文件的写法

namespace ChargedBH

theorem S12' (M q {" ".join(names)} : ℚ)
{hyp} :
    M * a2_x - q * E2_x + (q^2 - M^2) / 6 * (E_1_2_x + 2 * F_1_2_x) = 0 := by
  linear_combination {lc}

end ChargedBH
'''
(pathlib.Path(__file__).parent / 'ChargedBH/CrossCert.lean').write_text(out)
print('variables:', names)
