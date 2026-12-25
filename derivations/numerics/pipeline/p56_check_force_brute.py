"""Sec. 6.3.2 check: one-sided force at the particle at several times from the directly integrated amplitudes (e = 2e-4) vs the linearized F0 + e (Fc cos + Fs sin)."""
import sys, numpy as np
sys.path.insert(0,'.')
from scipy.integrate import quad
from ecc_core import ecc_orbit, ExtMode, src_general
from ecc_force import comps, force
import p46_ecc_force as P46
p=8.0; e=2e-4
chi=np.linspace(0,2*np.pi,3001)
def dtdchi(c): return p**2*np.sqrt((p-2)**2-4*e**2)/((p-2-2*e*np.cos(c))*(1+e*np.cos(c))**2*np.sqrt(p-6-2*e*np.cos(c)))
def dphidchi(c): return np.sqrt(p/(p-6-2*e*np.cos(c)))
t=np.array([quad(dtdchi,0,c,epsrel=1e-13,epsabs=0)[0] for c in chi]); ph=np.array([quad(dphidchi,0,c,epsrel=1e-13,epsabs=0)[0] for c in chi])
T=t[-1]; Om_r=2*np.pi/T; Om_ph=ph[-1]/T
E=np.sqrt((p-2-2*e)*(p-2+2*e)/(p*(p-3-e*e))); L=p/np.sqrt(p-3-e*e)
r=p/(1+e*np.cos(chi)); f=1-2/r
ut=E/f; uph=L/r**2; ur=np.sign(np.sin(chi))*np.sqrt(np.maximum(E**2-f*(1+L**2/r**2),0))
o=ecc_orbit(1.0,0.0,p,0.0)
for (l,m) in [(2,2),(2,0),(3,2)]:
    lin=P46.mode_task((1.0,0.0,p,0.0,l,m,'C'))[3]
    C={}; ems={}
    for n in (-1,0,1):
        wn=m*Om_ph+n*Om_r
        em=ExtMode(1.0,0.0,p,l,m,wn); ems[n]=(em,wn)
        Ks=np.array([em.K(r[i],src_general(1.0,0.0,r[i],0.0,l,m,ut[i],ur[i],uph[i])) for i in range(len(chi))])
        C[n]=np.trapezoid(np.exp(1j*wn*t-1j*m*ph)[:,None]*Ks*dtdchi(chi)[:,None],chi,axis=0)/T
    for idx in (300,750,1100):   # a few chi values
        tt=t[idx]; rr=r[idx]
        for side in '+-':
            tot={k:0j for k in ('Fr','Ft','Fph')}
            for n in (-1,0,1):
                em,wn=ems[n]; yo,yi=em.field(C[n],rr); y=yo if side=='+' else yi
                F=force(1.0,0.0,rr,0.0,m,wn,comps(1.0,0.0,l,em.parity,'C',rr,wn,y),em.parity,ut[idx],ur[idx],uph[idx])
                ph_=np.exp(-1j*wn*tt+1j*m*ph[idx])
                for k in tot: tot[k]+=F[k]*ph_
            cth=np.cos(Om_r*tt); sth=np.sin(Om_r*tt)
            msg=[]
            for k in ('Fr','Fph'):
                F0,Fc,Fs=lin[side][k]
                pred=F0*np.exp(1j*m*0)+e*(Fc*cth+Fs*sth)
                # brute contains the phase e^{i m (phi - Omega t)}... lin is w.r.t. phi_p reference: compare complex values directly
                msg.append(f'{k}: brute O(e) {(tot[k]-F0)/e:.6f} lin {Fc*cth+Fs*sth:.6f}')
            print(l,m,side,round(Om_r*tt,3),' | '.join(msg))
