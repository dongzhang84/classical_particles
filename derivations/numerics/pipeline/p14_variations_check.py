"""Check the first-order variations (generic h, F, f; diagonal x-dependent background metric) written in Sec. 4.1.2 for g -> g + eps h, F -> F + eps f:
  delta(4 pi T_ab) = f_ac F_b^c + F_ac f_b^c - F_ac F_bd h^cd - 1/4 h_ab F^2
                     - 1/4 g_ab (2 f_cd F^cd - 2 F_ce F_d^e h^cd),
  delta(nabla_b F^ab) = nabla_b (f^ab - h^ac F_c^b - h^bc F^a_c) + 1/2 F^ab nabla_b h ,  h = g^cd h_cd,
with F = dA, f = da, on a generic (non-vacuum) metric; compared with the exact eps-derivative."""
import sympy as sp, random
x = sp.symbols('x0:4'); eps = sp.symbols('epsilon')
random.seed(5)
def rpoly():
    return sum(sp.Rational(random.randint(-3, 3), 7)*x[i]*x[j] for i in range(4) for j in range(i, 4)) + sp.Rational(random.randint(1, 4), 5)*x[random.randint(0, 3)]
# diagonal but position-dependent (non-vacuum) background metric, so that the inverse stays cheap
g = sp.diag(-(1 + x[1]**2/5 + x[2]/7), 1 + x[1]/3, (1 + x[2]/4)**2, 1 + x[1]*x[3]/6)
h = sp.Matrix(4, 4, lambda i, j: 0)
for i in range(4):
    for j in range(i, 4):
        v = rpoly(); h[i, j] = v; h[j, i] = v
A = [rpoly() for _ in range(4)]; a = [rpoly() for _ in range(4)]
def Fof(Av): return sp.Matrix(4, 4, lambda i, j: sp.diff(Av[j], x[i]) - sp.diff(Av[i], x[j]))
F, f = Fof(A), Fof(a)
pt = {xi: sp.Rational(random.randint(1, 9), 10) for xi in x}
ginv0 = g.inv()
def inv_eps(G):
    # (g + eps h)^-1 to second order (Neumann series); only first order in eps is used
    return ginv0 - eps*ginv0*h*ginv0 + eps**2*ginv0*h*ginv0*h*ginv0
def T4pi(G, Fm):
    Gi = inv_eps(G)
    Fmix = Fm*Gi                       # F_a^c = F_ad g^dc
    F2 = sum(Fm[i, j]*(Gi*Fm*Gi)[i, j] for i in range(4) for j in range(4))
    return sp.Matrix(4, 4, lambda i, j: sum(Fm[i, c]*Fmix[j, c] for c in range(4)) - G[i, j]*F2/4)
def maxwell(G, Fm):
    Gi = inv_eps(G); sg = sp.sqrt(-G.det())
    Fup = Gi*Fm*Gi
    return [sum(sp.diff(sg*Fup[i, j], x[j]) for j in range(4))/sg for i in range(4)]
# exact first-order variations at the point
Te = (T4pi(g + eps*h, F + eps*f)).applyfunc(lambda e: sp.diff(e, eps).subs(eps, 0).subs(pt))
Me = [sp.diff(e, eps).subs(eps, 0).subs(pt) for e in maxwell(g + eps*h, F + eps*f)]
# formulas
gi = g.inv()
hup = gi*h*gi; F2 = sum(F[i, j]*(gi*F*gi)[i, j] for i in range(4) for j in range(4))
fF = sum(f[i, j]*(gi*F*gi)[i, j] for i in range(4) for j in range(4))
Fmix = F*gi; fmix = f*gi
FFh = sum(F[c, e]*Fmix[d, e]*hup[c, d] for c in range(4) for d in range(4) for e in range(4))
Tf = sp.Matrix(4, 4, lambda a_, b_: sum(f[a_, c]*Fmix[b_, c] + F[a_, c]*fmix[b_, c] for c in range(4))
               - sum(F[a_, c]*F[b_, d]*hup[c, d] for c in range(4) for d in range(4))
               - h[a_, b_]*F2/4 - g[a_, b_]*(2*fF - 2*FFh)/4)
Tf = Tf.applyfunc(lambda e: e.subs(pt))
# Maxwell formula: nabla_b X^{ab} for antisymmetric X = (1/sqrt g) d_b (sqrt g X^ab)
sg = sp.sqrt(-g.det())
fup = gi*f*gi; Fup = gi*F*gi; Fmixup = gi*F            # F^a_c = g^ad F_dc
X = sp.Matrix(4, 4, lambda i, j: fup[i, j] - sum(hup[i, c]*(F*gi)[c, j] for c in range(4)) - sum(hup[j, c]*Fmixup[i, c] for c in range(4)))
htr = sum(gi[i, j]*h[i, j] for i in range(4) for j in range(4))
Mf = [(sum(sp.diff(sg*X[i, j], x[j]) for j in range(4))/sg + sp.Rational(1, 2)*sum(Fup[i, j]*sp.diff(htr, x[j]) for j in range(4))).subs(pt) for i in range(4)]
print('max |delta(4 pi T) formula - exact| =', max(abs(sp.N(Tf[i, j] - Te[i, j], 30)) for i in range(4) for j in range(4)))
print('max |delta Maxwell formula - exact| =', max(abs(sp.N(Mf[i] - Me[i], 30)) for i in range(4)))
