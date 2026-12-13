"""Full dependency graph of lean_formalization_limits: all 97 nodes, coloured by evidence status,
after transitive reduction. Labels for the 42 upstream nodes of eom1 are taken from lim_fig_graph.py.
Writes ../figures/lim_full_graph.pdf via graphviz (dot + tred)."""
import json, subprocess
FC=''
N=json.load(open(FC+'lim_nodes.json')); B={x['id']:x for x in N}
src=open(FC+'lim_fig_graph.py').read()
lab=eval('{'+src.split('lab = {')[1].split('}\n')[0]+'}')
lab['eom1']='FIRST-ORDER\nEQUATION OF MOTION'
lab.update({
'A_Prule':'background-only terms\nassigned to singular field','A_ext':'same rule for magnetic,\ntime-dependent backgrounds',
'L_KN':'Kerr-Newman multipoles;\nuniqueness','L_ZPloc':'local coefficients of\nregular field (ZP)','L_G12':'Gralla 2012\nP-gauge argument',
'L_AB':'Alekseev-Belinski\nexact solution','L_Bonnor':'Bonnor balance\ncondition','L_FE':'moduli metric of two\nextremal black holes',
'ordH':'order counting\nof multipoles','gauge3':'pure-gauge test','mxfree':'Maxwell rows give\nno new constraint',
'GWcorr':'corrections to\nGW matrix','LieA':'Lie derivative of A\n(algebra)','match1':'near-far matching\nat first order',
'gcov1':'gauge covariance\nof first order','nolocal':'no local force\nfrom near zone','limits':'limits of the\nself-force (Table)',
'dipsol':'dipole solutions\nsatisfy ODEs','dmag':'magnetic dipole\nsolutions complete','dinv':'electric gauge\ninvariants','ddecay':'decaying solution\nsingular at horizon',
'dip0':'NO INDUCED\nDIPOLE','Pg':'P gauge exists','Rdef':'second-order regular\nfield (definition)','mass':'mass unchanged\nto required order',
'g00cubic':'cubic Fermi\ncoefficient of g00','eom2x':'explicit second-order\nequation','eom2vac':'second order\nin vacuum','eom2ev':'second order\nin electrovacuum',
'eom2':'SECOND-ORDER\nEQUATION OF MOTION','ck15':'vacuum m=3\ncondition','ck15alg':'m=3 condition\nis master relation','massalg':'mass flux\n(algebra)',
'crosscert':'cross-term\ncertificate','vacprem':'vacuum premise:\nno local term','l2tid':'l=2 tidal solution','cross0':'no cross terms with\nuniform fields',
'bgX':'background-only\nterm X','mpX':'MP test of X','evprem':'electrovacuum\npremise','gdiff':'difference from\nGralla definition',
'l0mass':'l=0 second-order\nresponse','Gcoef':'Gralla tidal\ncoefficients (algebra)','Gcorr':'corrections to\nGralla 2012',
'ABinvalg':'invariance of\nsurface gravity (algebra)','ABinv':'invariant form of\nexact solution','Bon0':'test-body limit:\nBonnor condition',
'B1':'closed form B1','B2':'B2 numerically','T1':'first-order test:\nat rest in regular field','naive':'naive split\nfails MP test',
'psi':'adapted split:\nMP closes','fifth':'residual away\nfrom extremality','r2L':'near-extremal\ntest-body Lagrangian','nearext':'near-extremal limit:\nno new structure'})
miss=[x['id'] for x in N if x['id'] not in lab]; assert not miss, miss
col={'O':('#e1d5e7','#9673a6'),'F':('#f4cccc','#a61c00'),'G':('#e6e6e6','#666666'),'E':('#fff2cc','#bf9000'),'B':('#cfe2f3','#1155cc'),'V':('#d9ead3','#38761d')}
# heavy borders: the four main results of Sec. 2.3 (the exact-solution test ends in T1 and psi)
main={'eom1','dip0','eom2','T1','psi'}
L=['digraph G {','rankdir=TB; nodesep=0.05; ranksep=0.16; ratio=fill; size="6.3,9.3"; splines=true; newrank=true;',
   'node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=11, margin="0.05,0.02", penwidth=1.0];',
   'edge [color="#9a9a9a", arrowsize=0.4, penwidth=0.6];']
for x in N:
    f,c=col[x['status']]; ex=', penwidth=2.4, fontsize=12' if x['id'] in main else ''
    L.append(f'"{x["id"]}" [label="{lab[x["id"]]}", fillcolor="{f}", color="{c}"{ex}];')
for x in N:
    for d in x['deps']: L.append(f'"{d}" -> "{x["id"]}";')
L.append('}')
red=subprocess.run(['tred'],input='\n'.join(L),capture_output=True,text=True).stdout
print('edges after tred',red.count('->'))
subprocess.run(['dot','-Tpdf','-o','../figures/lim_full_graph.pdf'],input=red,text=True,check=True)
