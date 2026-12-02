import sympy as sp, pickle
res = pickle.load(open('eom2_explicit_res.pkl', 'rb'))
M, q, t = sp.symbols('M q t')
a = sp.symbols('a1:4'); E = sp.symbols('E1:4')
# λ0: should be  -(a_i - q/M E_i)? print
for i, (s0, s1, s2) in enumerate(res):
    print('λ0', i, sp.factor(s0))
# replace E by M a / q (zeroth order) and Ed by M ad/q
ad = sp.symbols('a1d:4'); Ed = sp.symbols('E1d:4')
zsub = {E[i]: M * a[i] / q for i in range(3)}
zsub.update({Ed[i]: M * ad[i] / q for i in range(3)})
out = []
for i, (s0, s1, s2) in enumerate(res):
    s1z = sp.expand(s1.subs(zsub)); s2z = sp.expand(s2.subs(zsub))
    print('λ1 component', i, 'terms after Ma=qE:', len(sp.Add.make_args(s1z)))
    print('   ', s1z)
    print('λ2 component', i, 'terms after Ma=qE:', len(sp.Add.make_args(s2z)))
    out.append((s1z, s2z))
pickle.dump(out, open('eom2_explicit_reduced.pkl', 'wb'))
