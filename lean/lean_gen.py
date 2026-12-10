"""Generate ChargedBH/Data.lean from the blind-recomputation results.

Input: ../derivations/p1/code/blind_results.json (Maxima ctensor, stage 2; agrees element by
element with our own SymPy results, see docs/charged_bh_motion/verification/blind/verif_blind_report.md).
Table 5 generators and the printed literature values (Appendix C) are transcribed from the
paper below and marked as such.  Run:  python3 lean_gen.py  (writes ChargedBH/Data.lean)."""
import json, re, pathlib

SRC = pathlib.Path(__file__).parent / '../derivations/p1/code/blind_results.json'
d = json.load(open(SRC))
ROWS = ['A', 'B', 'C', 'D', 'E', 'F', 'X', 'Y', 'Z']
DATA = ['D^A', 'D^C', 'D^E', 'D^F', 'E^0', 'E^C']
UNK = ['H^A', 'H^D', 'H^E', 'H^F', 'Kdot^B', 'Kdot^C', "H'", "Kdot'^B", "Kdot'^C"]


def lean(expr):
    """Maxima linear syntax (only +,-,*,/, parentheses, M, q, integers) -> Lean term over ℚ."""
    e = expr.strip()
    assert re.fullmatch(r"[0-9Mqcxyz+\-*/() ]+", e), expr
    return '(' + e + ')'


def mat(cols, name, doc):
    lines = [f'/-- {doc} -/', f'def {name} (M q : ℚ) : Fin 9 → Fin {len(cols)} → ℚ :=']
    body = []
    for r in ROWS:
        body.append('![' + ', '.join(lean(d['B1'][f'R^{r},{c}']) for c in cols) + ']')
    lines.append('  ![' + ',\n    '.join(body) + ']')
    return '\n'.join(lines)


def gauge_inputs():
    out = []
    for k, g in d['B4'].items():
        vec = {}
        for c in DATA + UNK:
            comps = g['inputs'][c].strip('[]').split(',')
            x = comps[0].strip()
            # every input is (coefficient) * c_x ; divide out cx
            coef = '0' if x == '0' else re.sub(r'\bcx\b', '1', x)
            assert 'cy' not in coef and 'cz' not in coef, (k, c, x)
            vec[c] = lean(coef)
        out.append((k, g['description'], vec))
    return out


header = '''module

public import Mathlib

/-!
# 数据（由 `lean_gen.py` 生成，勿手改）

系数矩阵取自 `derivations/p1/code/blind_results.json`（阶段 2 的 Maxima ctensor 独立实现，
与我们的 SymPy 结果逐元一致）。行序 `R^A,R^B,R^C,R^D,R^E,R^F,R^X,R^Y,R^Z`；
数据列序 `D^A,D^C,D^E,D^F,E^0,E^C`；未知列序 `H^A,H^D,H^E,H^F,K̇^B,K̇^C,H',K̇'^B,K̇'^C`。
所有矩阵元都是常空间矢量前的系数，作为 `M q : ℚ` 的函数。
-/

@[expose] public section

set_option linter.unusedVariables false
set_option linter.style.longLine false  -- 生成文件，矩阵行较长

namespace ChargedBH
'''
parts = [header]
parts.append(mat(DATA, 'AD', '数据块 `A_D`（9×6），元素是 `M`、`q` 的一次式。'))
for r in ROWS:
    for c in UNK:
        assert not re.search(r'[Mq]', d['B1'][f'R^{r},{c}']), (r, c)  # unknown block is pure rational
parts.append(mat(UNK, 'Ufull', '未知块（9×9），元素与 `M`、`q` 无关；保留参数只为统一形式。'))
parts.append('''/-- 未知块 `U`（9×9，有理数）。 -/
def U : Fin 9 → Fin 9 → ℚ := Ufull 0 0

/-- 正文 §3.3 的左零向量（行序 A…Z）。 -/
def w₁ : Fin 9 → ℚ := ![0, -2/3, 0, 2/3, 1, 0, 0, 0, 0]
def w₂ : Fin 9 → ℚ := ![-1, -2/3, 0, 1, 0, 1, 0, 0, 0]
def w₃ : Fin 9 → ℚ := ![0, 1, 3, 0, 0, 0, 0, 0, 0]
def w₄ : Fin 9 → ℚ := ![0, 0, 0, 0, 0, 0, 0, 1, 3]
''')
# gauge inputs: from blind B4 and from Table 5 of the paper
T5 = {  # Appendix A, Table 5 (transcribed from the paper); coefficient of c
    'table5_xi0': ('ξ₀ = t (c·x)', {'D^A': '2', 'D^C': '1', 'Kdot^B': '-2*M', "H'": 'q', "Kdot'^C": 'q'}),
    'table5_xi_cx_x': ('ξᵢ = (c·x) xᵢ', {'D^E': '2', 'D^F': '2', 'H^A': '-2*M', 'H^D': '4*M', 'H^F': '-2*M', "H'": 'q'}),
    'table5_xi_r2c': ('ξᵢ = r² cᵢ', {'D^E': '4', 'H^A': '-2*M', 'H^E': '4*M', 'H^F': '-2*M', "H'": 'q'}),
    'table5_chi': ('χ = t (c·x)', {'E^0': '1', 'E^C': '1'}),
}
gens = [(k, desc, {c: lean(v.get(c, '0')) for c in DATA + UNK}) for k, (desc, v) in T5.items()]
gens += [('blind_' + k, desc, vec) for k, desc, vec in gauge_inputs()]
for k, desc, vec in gens:
    nm = re.sub(r'\W', '_', k)
    parts.append(f'/-- 纯规范输入：{desc}（{"正文附录 A 表 6" if k.startswith("table5") else "盲算 B4"}）。数据部分。 -/\n'
                 f'def gd_{nm} (M q : ℚ) : Fin 6 → ℚ := ![' + ', '.join(vec[c] for c in DATA) + ']')
    parts.append(f'/-- 同上，未知部分。 -/\n'
                 f'def gu_{nm} (M q : ℚ) : Fin 9 → ℚ := ![' + ', '.join(vec[c] for c in UNK) + ']')
names = [re.sub(r'\W', '_', k) for k, _, _ in gens]
parts.append('/-- GW 原印值（附录 C 表 8，乘以 −1/2 后）替换进数据块后的矩阵。 -/\n'
             'def ADgw (M q : ℚ) : Fin 9 → Fin 6 → ℚ := fun i j =>\n'
             '  if i = 0 ∧ j = 1 then 0\n'
             '  else if i = 5 ∧ j = 0 then 0\n'
             '  else if i = 5 ∧ j = 1 then -3/2 * M\n'
             '  else if i = 5 ∧ j = 2 then 3/2 * M\n'
             '  else if i = 5 ∧ j = 3 then -9/2 * M\n'
             '  else AD M q i j')
parts.append('end ChargedBH\n')
out = pathlib.Path(__file__).parent / 'ChargedBH/Data.lean'
out.write_text('\n\n'.join(parts))
print('wrote', out, 'with', len(gens), 'gauge inputs:', names)
