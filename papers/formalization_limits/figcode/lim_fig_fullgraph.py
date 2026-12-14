"""Full dependency graph of lean_formalization_limits in two parts (all 97 nodes), coloured by evidence
status, after transitive reduction. Part a: solution family, near-zone structure, coefficient matrix,
first order. Part b: second order, exact solution, corrections; dashed boxes are part-a nodes it uses.
Writes ../figures/lim_full_graph_a.pdf and lim_full_graph_b.pdf via graphviz (dot, tred, unflatten)."""
import json, subprocess, sys
from lim_legend import legend
OUTDIR = sys.argv[1] if len(sys.argv) > 1 else '../figures'
FC=''
src=open('lim_fig_fullgraph_labels.py').read()
# reuse labels and colours from the full-graph script
ns={}; exec(src.split("miss=")[0].replace("FC=''","FC='%s'"%FC), ns)
N,B,LAB=ns['N'],ns['B'],ns['lab']
col={'O':('#e1d5e7','#9673a6'),'F':('#f4cccc','#a61c00'),'G':('#e6e6e6','#666666'),'E':('#fff2cc','#bf9000'),'B':('#cfe2f3','#1155cc'),'V':('#d9ead3','#38761d')}
partB_groups={'§5 二阶','§6 精确解'}
A=set(); Bp=set()
for x in N:
    g=x['g']
    if g in partB_groups or x['id'] in ('Gcoef','Gcorr'): Bp.add(x['id'])
    elif g!='文献': A.add(x['id'])
users={x['id']:set() for x in N}
for x in N:
    for d in x['deps']: users[d].add(x['id'])
for x in N:
    if x['g']=='文献':
        (A if any(u in A for u in users[x['id']]) or not users[x['id']] else Bp).add(x['id'])
# A_Prule, A_ext are premises used only by second order: move to B
for i in ('A_Prule','A_ext'):
    A.discard(i); Bp.add(i)
UNF=4
main={'eom1','dip0','eom2','T1','psi'}
import textwrap
def draw(nodes, stubs, out, fs, dashed=False, wrap=None, with_legend=True):
    lab = {k: '\n'.join(textwrap.wrap(v.replace('\n', ' '), wrap, break_long_words=False, break_on_hyphens=False)) for k, v in LAB.items()} if wrap else LAB
    L=['digraph G {','rankdir=TB; nodesep=0.06; ranksep=0.14; splines=true;',
       f'node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize={fs}, margin="0.06,0.025", penwidth=1.0];',
       'edge [color="#9a9a9a", arrowsize=0.45, penwidth=0.7];']
    for i in sorted(stubs):
        L.append(f'"{i}" [label="{lab[i]}", fillcolor="white", color="#999999", style="rounded,dashed", fontcolor="#666666"];')
    for x in N:
        if x['id'] in nodes:
            f,c=col[x['status']]; ex=', penwidth=2.4' if x['id'] in main else ''
            L.append(f'"{x["id"]}" [label="{lab[x["id"]]}", fillcolor="{f}", color="{c}"{ex}];')
    allowed=nodes|stubs
    for x in N:
        if x['id'] in nodes:
            for d in x['deps']:
                if d in allowed: L.append(f'"{d}" -> "{x["id"]}";')
    if with_legend: L.append(legend(16))
    L.append('}')
    red=subprocess.run(['tred'],input='\n'.join(L),capture_output=True,text=True).stdout
    red=subprocess.run(['unflatten','-l',str(UNF),'-f','-c','4'],input=red,capture_output=True,text=True).stdout if UNF else red
    print(out, 'edges drawn', red.count('->'))
    subprocess.run(['dot','-Tpdf','-o',out],input=red,text=True,check=True)
stubsB={d for x in N if x['id'] in Bp for d in x['deps'] if d in A}
# narrower labels make part a fit the portrait page and part b the landscape page
# part a: no legend inside the layout (it pushed the graph to the right). The legend is a separate
# file, lim_legend.pdf, placed above the graph in LaTeX.
draw(A,set(),OUTDIR+'/lim_full_graph_a.pdf',11,wrap=16,with_legend=False)
subprocess.run(['dot','-Tpdf','-o',OUTDIR+'/lim_legend.pdf'],input='digraph L {\ngraph [margin=0, pad=0];\n'+legend(16)+'\n}',text=True,check=True); draw(Bp,stubsB,OUTDIR+'/lim_full_graph_b.pdf',11,dashed=True,wrap=16)
print('A',len(A),'B',len(Bp),'stubs',len(stubsB), sorted(stubsB))
