"""Keten fon perde yuzeyi: perde.py <calisma klasoru> -> perde.npz (numpy yeter)
Az sayida, derin ve birbirine benzemeyen pile; pile genisligi, derinligi ve yeri yukseklikle yavasca degisir."""
import numpy as np, sys, math
S=sys.argv[1]; r=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 4)
X0,X1,YM,ZU,ZA=.362,.588,.520,2.45,.10; NU,NV=420,300; YP=8   # YP: yarim pile sayisi
def egri(n,k,guc):   # n noktada, k dugumlu yumusak rastgele egri
    q=r.normal(0,1,k+3); x=np.linspace(0,k-1e-6,n); i=x.astype(int); t=x-i
    return guc*((1-t)**3*q[i]+(3*t**3-6*t*t+4)*q[i+1]+(-3*t**3+3*t*t+3*t+1)*q[i+2]+t**3*q[i+3])/6*1.6
v=np.linspace(0,1,NV); u=np.linspace(0,1,NU)
taban=np.array([.9,1.5,.75,1.1,1.6,.7,1.25,.85,1.45,1.0])[:YP]*r.uniform(.9,1.1,YP)
gen=np.stack([b*np.exp(egri(NV,4,.20)) for b in taban],1); gen/=gen.sum(1,keepdims=True); sin_=np.concatenate([np.zeros((NV,1)),np.cumsum(gen,1)],1)
der=np.stack([b*np.exp(egri(NV,3,.16)) for b in np.array([.030,.043,.031,.040,.047,.027,.041,.033,.045,.034])[:YP]],1)*(.80+.28*np.sin(np.clip(v*1.25,0,1)*math.pi/2))[:,None]
der[:,5]*=1-.55*np.clip((v-.25)/.4,0,1)   # bir pile asagiya dogru acilip kaybolur
P=np.zeros((NV,NU,3)); gz=np.arange(YP+1)
for i in range(NV):
    f=np.interp(u,sin_[i],gz); k=np.arange(YP)+.5; a=np.interp(f,k,der[i]); c=np.cos(f*math.pi); y=np.sign(c)*np.abs(c)**.86
    P[i,:,0]=X0+(X1-X0)*u+.0085*np.sin(2*math.pi*f)*(a/.036)**1.5; P[i,:,1]=YM-a*y+.006*np.sin(u*5+v[i]*3)
# butun pileler hafifce salinir + ince dikey burusuklar
P[...,0]+=egri(NV,3,.0045)[:,None]*(.4+u); ince=np.stack([egri(NU,46,1) for _ in range(9)]); t=v*7.99; i=t.astype(int); t=(t-i)[:,None]; t=t*t*(3-2*t); P[...,1]+=.0011*((1-t)*ince[i]+t*ince[np.minimum(i+1,8)])
P[...,2]=(ZU-(ZU-ZA)*v)[:,None]
L=np.linalg.norm(np.diff(P[NV//2],axis=0),axis=1).sum(); h=P[(P[...,2]>.7)&(P[...,2]<1.7)]
np.savez_compressed(S+'/perde.npz',P=P.astype('f'),WF=L,H=ZU-ZA); print('KONTROL perde kumas eni',L.round(2),'x',h[:,0].min().round(3),h[:,0].max().round(3),'y',h[:,1].min().round(3),h[:,1].max().round(3))
