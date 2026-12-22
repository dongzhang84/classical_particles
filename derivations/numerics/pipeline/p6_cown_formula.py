"""Invariant first-order equilibrium shift in terms of the regular fields at the particle.
With N = sqrt(H), N0 = sqrt(f), Phi0 = Q/r, and dN, dPhi the first-order regular fields,
  C_own = [ dN'/N0' - dPhi'/Phi0' - (ln(N0'/Phi0'))' dN/N0' ]_{r=b}.
Checks: (1) invariance under a static radial gauge shift dN -> dN + xi N0', dPhi -> dPhi + xi Phi0'
(with the particle staying at coordinate r = b); (2) inserting the regular fields of the RN charge
mode, dN = alpha_Q d sqrt(f)/dQ, dPhi = alpha_Q/r, reproduces eq. (3.19)."""
import sympy as sp
r, M, Q, b, q, xi0, xi1, xi2 = sp.symbols('r M Q b q xi0 xi1 xi2', positive=True)
f = 1 - 2*M/r + Q**2/r**2
N0, P0 = sp.sqrt(f), Q/r
def Cown(dN, dP):
    e = sp.diff(dN, r)/sp.diff(N0, r) - sp.diff(dP, r)/sp.diff(P0, r) - sp.diff(sp.log(sp.diff(N0, r)/sp.diff(P0, r)), r)*dN/sp.diff(N0, r)
    return e.subs(r, b)
xi = xi0 + xi1*(r - b) + xi2*(r - b)**2
print('gauge shift changes C_own by:', sp.simplify(Cown(xi*sp.diff(N0, r), xi*sp.diff(P0, r))))
aQ = q*(M**2 - Q**2)/(M*b - Q**2)
c = Cown(aQ*sp.diff(N0, Q), aQ/r)
target = -M**2*b**2*q*(M**2 - Q**2)/(Q*(M*b - Q**2)**3)
print('charge mode minus (3.19):', sp.simplify(c - target))
