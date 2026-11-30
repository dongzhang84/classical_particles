"""Stage 5: check the closed form of Delta'(Q, l) against the exact per-Q results of
ab_fifth_symbolic.py (see ab_fifth_symbolic_out.txt) and its large-R limit."""
import sympy as sp
l, Q, lam = sp.symbols('l Q lam')
G = (Q**2 - 1)**2 / 5 * (l**2 - l / 4 + sp.Rational(5, 4) * (Q**2 - 1)) / ((l + 1 - Q**2)**3 * (l**2 + Q**2 - 1))
res = {'2': 9*(4*l**2-l+15)/(20*(l**5-9*l**4+30*l**3-54*l**2+81*l-81)),
       '3/2': 5*(16*l**2-4*l+25)/(256*l**5-960*l**4+1520*l**3-1700*l**2+1500*l-625),
       '1/2': 9*(16*l**2-4*l-15)/(5*(256*l**5+576*l**4+240*l**3-324*l**2-324*l-81)),
       '3': 16*(4*l**2-l+40)/(5*(l**5-24*l**4+200*l**3-704*l**2+1536*l-4096)),
       '5/4': 324*(64*l**2-16*l+45)/(5*(65536*l**5-110592*l**4+99072*l**3-73872*l**2+34992*l-6561)),
       '7/4': 4356*(64*l**2-16*l+165)/(5*(65536*l**5-405504*l**4+971520*l**3-1411344*l**2+1724976*l-1185921))}
for q, e in res.items():
    print('Q =', q, ' closed form - exact =', sp.simplify(G.subs(Q, sp.Rational(q)) - e))
fresh = {('5/3', '7'): sp.Rational(1025856, 237235555), ('2/3', '13/2'): sp.Rational(517500, 3074622883),
         ('7/3', '30'): sp.Rational(29097, 123799225), ('3/2', '10'): sp.Rational(317, 694575)}
for (q, L), v in fresh.items():
    print('Q =', q, 'l =', L, ' closed form - exact =', G.subs({Q: sp.Rational(q), l: sp.Rational(L)}) - v)
print('R^3 Delta\' as R -> oo:', sp.factor(sp.limit(G.subs(l, 1 / lam - 1) / lam**3, lam, 0)))
