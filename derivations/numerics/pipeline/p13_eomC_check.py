"""Check that the covariant first-order equation of motion of case C,
  m a^a = q F^a_b u^b + q f^a_b u^b - m P^{ad}(nabla_c h_db - 1/2 nabla_d h_cb) u^c u^b
          - q P^a_e h^{ed} F_db u^b - 1/2 q h_uu F^a_d u^d ,
reduces on the worldline, in accelerated Fermi coordinates, to the first paper's
  F_i = q f_i0 - m h_i0,0 + 1/2 m h_00,i - 1/2 q h_00 E_i      (eq. 4.6),
using m a_i = q E_i (E_i = F_i0).  On the worldline: g = eta, u = (1,0,0,0),
Gamma^i_00 = a_i, Gamma^0_0i = Gamma^0_i0 = a_i, all others zero."""
import sympy as sp
m, q = sp.symbols('m q')
a = sp.symbols('a1:4'); E = [q*0 + m*ai/q for ai in a]          # E_i = m a_i / q
h = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f'h{min(i,j)}{max(i,j)}'))
dh = {(c, i, j): sp.Symbol(f'd{c}h{min(i,j)}{max(i,j)}') for c in range(4) for i in range(4) for j in range(4)}
fR = sp.Matrix(4, 4, lambda i, j: 0)
fs = {(i, j): sp.Symbol(f'f{i}{j}') for i in range(4) for j in range(4) if i < j}
for (i, j), v in fs.items():
    fR[i, j] = v; fR[j, i] = -v
eta = sp.diag(-1, 1, 1, 1)
F = sp.zeros(4)
for i in range(1, 4):
    F[i, 0] = E[i - 1]; F[0, i] = -E[i - 1]          # F_i0 = E_i (magnetic part irrelevant here, set 0)
Gam = [[[0]*4 for _ in range(4)] for _ in range(4)]
for i in range(1, 4):
    Gam[i][0][0] = a[i - 1]; Gam[0][0][i] = a[i - 1]; Gam[0][i][0] = a[i - 1]
def nabla_h(c, i, j):     # nabla_c h_ij on the worldline
    return dh[(c, i, j)] - sum(Gam[d][c][i]*h[d, j] + Gam[d][c][j]*h[i, d] for d in range(4))
u = [1, 0, 0, 0]
P = eta + sp.Matrix(4, 1, [-1, 0, 0, 0])*sp.Matrix(1, 4, [-1, 0, 0, 0])   # P^{ab} = eta^{ab} + u^a u^b
huu = h[0, 0]
out = []
for ai in range(1, 4):
    grav = -m*sum(P[ai, d]*(nabla_h(0, d, 0) - sp.Rational(1, 2)*nabla_h(d, 0, 0)) for d in range(4))
    Fu = [sum(eta[x, y]*F[y, 0] for y in range(4)) for x in range(4)]   # F^x_b u^b = eta^{xy} F_{y0}
    em = q*sum(eta[ai, y]*fR[y, 0] for y in range(4))
    cross1 = -q*sum(P[ai, e]*h[e, d]*F[d, 0] for e in range(4) for d in range(4))    # h^{ed} with eta raising
    cross1 = -q*sum(P[ai, e]*sum(eta[e, x]*eta[d, y]*h[x, y] for x in range(4) for y in range(4))*F[d, 0]
                    for e in range(4) for d in range(4))
    cross2 = -sp.Rational(1, 2)*q*huu*Fu[ai]
    total = sp.expand(em + grav + cross1 + cross2)
    target = sp.expand(q*fR[ai, 0] - m*dh[(0, ai, 0)] + sp.Rational(1, 2)*m*dh[(ai, 0, 0)] - sp.Rational(1, 2)*q*h[0, 0]*E[ai - 1])
    print(f'i={ai}: covariant - (4.6) =', sp.simplify(total - target))
