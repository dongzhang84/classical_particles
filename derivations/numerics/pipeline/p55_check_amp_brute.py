"""Sec. 6.3.1 check: O(e) amplitudes C_{+-1} from direct Fourier integration over an exact Schwarzschild eccentric geodesic (p = 8, e = 1e-4) vs the linearized formula (eq. isco-Cn)."""
import sys, numpy as np
sys.path.insert(0,'.')
from scipy.integrate import quad, cumulative_trapezoid
from ecc_core import ecc_orbit, ExtMode, src_general
p=8.0; e=1e-4; M=1.0
chi=np.linspace(0,2*np.pi,4001)
def dtdchi(c): return p**2*np.sqrt((p-2)**2-4*e**2)/((p-2-2*e*np.cos(c))*(1+e*np.cos(c))**2*np.sqrt(p-6-2*e*np.cos(c)))
def dphidchi(c): return np.sqrt(p/(p-6-2*e*np.cos(c)))
# high accuracy cumulative integrals
t=np.array([quad(dtdchi,0,c,epsabs=0,epsrel=1e-13)[0] for c in chi]); ph=np.array([quad(dphidchi,0,c,epsabs=0,epsrel=1e-13)[0] for c in chi])
T=t[-1]; Om_r=2*np.pi/T; Om_ph=ph[-1]/T
E=np.sqrt((p-2-2*e)*(p-2+2*e)/(p*(p-3-e*e))); L=p/np.sqrt(p-3-e*e)
r=p/(1+e*np.cos(chi)); f=1-2/r
ut=E/f; uph=L/r**2; ur=np.sign(np.sin(chi))*np.sqrt(np.maximum(E**2-f*(1+L**2/r**2),0))
ur=np.where(np.abs(np.sin(chi))<1e-12,0,ur)
o=ecc_orbit(1.0,0.0,p,0.0)
print('Om_r exact',Om_r,' linear varpi',o['varpi'],'  Om_ph',Om_ph,o['Om'])
import p46_ecc_force as P46
for (l,m) in [(2,2),(3,1),(2,0),(3,3)]:
    for n in (1,-1):
        wn=m*Om_ph+n*Om_r
        em=ExtMode(1.0,0.0,p,l,m,wn)
        Ks=np.array([em.K(r[i],src_general(1.0,0.0,r[i],0.0,l,m,ut[i],ur[i],uph[i])) for i in range(len(chi))])
        integrand=np.exp(1j*wn*t-1j*m*ph)[:,None]*Ks*dtdchi(chi)[:,None]
        Cn=np.trapezoid(integrand,chi,axis=0)/T
        # linear prediction: replicate mode_task's Cn
        ut0,uph0,Om,vp=o['ut'],o['uph'],o['Om'],o['varpi']
        emn=ExtMode(1.0,0.0,p,l,m,m*Om+n*vp)
        src=lambda rs,a,b,c: src_general(1.0,0.0,rs,0.0,l,m,a,b,c)
        h=4e-4*p; du=1e-6
        Kr=lambda rs: emn.K(rs,src(rs,ut0,0.0,uph0))
        dK=(-Kr(p+2*h)+8*Kr(p+h)-8*Kr(p-h)+Kr(p-2*h))/(12*h)
        a=src(p,ut0+du*o['dut_c'],0,uph0+du*o['duph_c']); b=src(p,ut0-du*o['dut_c'],0,uph0-du*o['duph_c'])
        dc={k:(a[k]-b[k])/(2*du) for k in a}
        a=src(p,ut0,du*o['ur_s'],uph0); b=src(p,ut0,-du*o['ur_s'],uph0)
        ds={k:(a[k]-b[k])/(2*du) for k in a}
        K0=emn.K(p,src(p,ut0,0,uph0))
        Clin=0.5*(o['dr_c']*dK+emn.K(p,dc))+0.5j*n*(emn.K(p,ds)-1j*m*o['dphi_s']*K0)
        print(l,m,n,' brute/e:',np.round(Cn/e,6)[:2],' linear:',np.round(Clin,6)[:2], ' rel',np.max(np.abs(Cn/e-Clin))/np.max(np.abs(Clin)))
