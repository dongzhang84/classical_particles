# Independent check of the paper's appendices (2026-12-02).
import sympy as sp
t,r,th,ph,M,q=sp.symbols('t r theta phi M q',positive=True)
X=sp.Function('X')(r); Y=sp.Function('Y')(r)
f=1-2*M/r+q**2/r**2; D=r**2*f
co=[t,r,th,ph]
g=sp.diag(-f,1/f,r**2,r**2*sp.sin(th)**2); A=[-q/r,0,0,0]
xi=[0,X*sp.cos(th),-Y*sp.sin(th)/r**2,0]
# Lie derivative of metric
Lg=sp.Matrix(4,4,lambda a,b: sum(xi[c]*sp.diff(g[a,b],co[c])+g[c,b]*sp.diff(xi[c],co[a])+g[a,c]*sp.diff(xi[c],co[b]) for c in range(4)))
LA=[sum(xi[c]*sp.diff(A[a],co[c])+A[c]*sp.diff(xi[c],co[a]) for c in range(4)) for a in range(4)]
S=sp.simplify
dH0=S(Lg[0,0]/(f*sp.cos(th))); dH2=S(Lg[1,1]*f/sp.cos(th)); dK=S(Lg[2,2]/(r**2*sp.cos(th))); dh1=S(-Lg[1,2]/sp.sin(th)); dat=S(LA[0]/sp.cos(th))
print('dH0', S(dH0-2*(q**2-M*r)/(r*D)*X))
print('dH2', S(dH2-(2*sp.diff(X,r)+2*(q**2-M*r)/(r*D)*X)))
print('dK ', S(dK-2*(r*X-Y)/r**2))
print('dh1', S(dh1-(r**3*X+(r*sp.diff(Y,r)-2*Y)*D)/(r*D)))
print('dat', S(dat-q/r**2*X))
rp,rm=sp.symbols('r_p r_m',positive=True)
Dp=(r-rp)*(r-rm)
print('pf ', S(((r**2-rp*rm)/(r*Dp))-(-1/r+1/(r-rp)+1/(r-rm))))
v1=1/Dp**2
print("v''/v'", S(sp.diff(v1,r)/v1-(-2/r-2*(r**2-rp*rm)/(r*Dp))))
