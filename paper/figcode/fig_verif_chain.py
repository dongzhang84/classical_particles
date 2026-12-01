"""Simplified dependency graph of the first-order equation of motion (App. D).
Condensed from docs/verif_blueprint.md (eom1 upstream); colours = kind of evidence.
Writes figures/verif_chain_cn.pdf and figures/verif_chain_en.pdf (needs graphviz `dot`)."""
import subprocess, pathlib
here = pathlib.Path(__file__).resolve().parent
COL = {'F': ('#f4cccc', '#a61c00'), 'G': ('#e6e6e6', '#666666'), 'E': ('#fff2cc', '#bf9000'),
       'B': ('#cfe2f3', '#1155cc'), 'V': ('#d9ead3', '#38761d')}
# id: (status, cn label, en label)
NODES = {
    'fam':    ('F', '解族与匹配渐近展开\n（假设 (i)–(iii)）', 'Solution family and\nmatched expansions\n(assumptions (i)–(iii))'),
    'H':      ('F', '近区零阶为 RN\n（假设 (H)）', 'Near-zone background\nis RN (assumption (H))'),
    'lit':    ('G', 'Fermi 坐标展开\n奇异场的局部结构', 'Fermi-coordinate expansion,\nlocal structure of\nthe singular field'),
    'hier':   ('E', '逐阶近区方程\n约化到 ℓ=1 块', 'Near-zone hierarchy,\nreduction to the ℓ=1 block'),
    'data':   ('E', '近区二阶的远区数据\n（奇异场不进入）', 'Far-zone data at\nsecond near-zone order\n(singular field drops out)'),
    'dim':    ('E', '量纲与宇称论证\n（近区不产生局部力）', 'Dimension and parity\n(no local force\nfrom the near zone)'),
    'RN':     ('B', 'RN 各向同性展开 (14)', 'Isotropic RN\nexpansion (14)'),
    'matrix': ('B', '系数矩阵 (21)\n135 个元素', 'Coefficient matrix (21)\n135 entries'),
    'near1':  ('B', '近区一阶解', 'First-order\nnear-zone solution'),
    'w1s':    ('B', '源项 (32)', 'Source term (32)'),
    'master': ('V', '零空间与主关系 (26)\nMaxwell 行无独立约束', 'Null space and\nmaster relation (26);\nno independent\nMaxwell constraint'),
    'lor0':   ('V', '零阶 Lorentz 力', 'Zeroth-order\nLorentz force'),
    'subst':  ('V', '代入主关系\n与 (36) 等价', 'Substitution into the\nmaster relation\nequals (36)'),
    'eom1':   ('E', '一阶运动方程 (36)', 'First-order equation\nof motion (36)'),
}
EDGES = [('fam', 'hier'), ('H', 'RN'), ('hier', 'matrix'), ('RN', 'matrix'), ('matrix', 'master'),
         ('master', 'lor0'), ('matrix', 'near1'), ('lor0', 'near1'), ('near1', 'w1s'), ('master', 'w1s'),
         ('dim', 'w1s'), ('hier', 'dim'), ('lit', 'data'), ('fam', 'data'), ('data', 'subst'),
         ('w1s', 'subst'), ('master', 'subst'), ('subst', 'eom1')]
LEG = {'cn': {'F': '假设', 'G': '文献', 'E': '文中论证', 'B': '独立重算', 'V': 'Lean 证明'},
       'en': {'F': 'Assumption', 'G': 'Literature', 'E': 'Argument in text', 'B': 'Independent recomputation',
              'V': 'Proved in Lean'}}
def eqn(lang):
    import re
    aux = (here.parent / f'paper_{lang}.aux').read_text(encoding='utf-8')
    return {k: re.search(r'\\newlabel\{' + k + r'\}\{\{(\d+)\}', aux).group(1)
            for k in ('eq:RN', 'eq:matrix', 'eq:w1s', 'eq:master', 'eq:eom1')}
for lang, font in (('cn', 'Hiragino Sans GB'), ('en', 'Helvetica')):
    num = eqn(lang)
    sub = {'(14)': f"({num['eq:RN']})", '(21)': f"({num['eq:matrix']})", '(32)': f"({num['eq:w1s']})",
           '(26)': f"({num['eq:master']})", '(36)': f"({num['eq:eom1']})"}
    L = ['digraph G {', 'rankdir=TB; nodesep=0.25; ranksep=0.35;',
         f'node [shape=box, style="rounded,filled", fontname="{font}", fontsize=11, margin="0.10,0.05", penwidth=1.2];',
         'edge [color="#7f7f7f", arrowsize=0.6, penwidth=0.9];',
         '{rank=same; fam; H; lit;}']
    for k, (st, cn, en) in NODES.items():
        lab = cn if lang == 'cn' else en
        for a, b in sub.items(): lab = lab.replace(a, b)
        f, c = COL[st]
        pw = ', penwidth=2.2' if k == 'eom1' else ''
        L.append(f'"{k}" [label="{lab}", fillcolor="{f}", color="{c}"{pw}];')
    L += [f'"{a}" -> "{b}";' for a, b in EDGES]
    for st, nm in LEG[lang].items():
        f, c = COL[st]; L.append(f'"leg{st}" [label="{nm}", fillcolor="{f}", color="{c}", fontsize=10];')
    L.append(' '.join(f'"leg{a}" -> "leg{b}" [style=invis];' for a, b in zip('FGEB', 'GEBV')))
    L.append('{rank=same; legF; legG; legE; legB; legV;}')
    L.append('"eom1" -> "legF" [style=invis];')
    L.append('}')
    out = here.parent / 'figures' / f'verif_chain_{lang}.pdf'
    subprocess.run(['dot', '-Tpdf', '-o', str(out)], input='\n'.join(L).encode(), check=True)
    print('wrote', out)
