"""Mo phong CSV ZnO (Phong NC phat trien, 30/12/2026) [MP].
Mo hinh: N doan noi tiep, moi doan C // R(u) phi tuyen (alpha=8). Field probe ly tuong.
Chi so: H2 = I_R(B2) / I_R(tham chieu ap); B2 dung hai bac 3 (B2-3) hoac bac 5 (B2-5).
Gioi han: khong co dien dung ky sinh xuong dat (phan bo ap deu), khong nhieu do, probe ly tuong.
"""
import numpy as np
f=50; w=2*np.pi*f; N=2000; T=1/f
t=np.arange(0,8*T,T/N); dt=t[1]-t[0]; sl=slice(-2*N,None)
IC=1.0; IR=0.12; A=8  # mA dinh
def volt(h3=0,p3=0,h5=0,p5=0,shift=0):
    x=w*t+shift
    return np.sin(x)+h3*np.sin(3*x+p3)+h5*np.sin(5*x+p5)
def nsec(n,u,lin=0.0,age=1.0,eps=0.0,uadj=None):
    Cs=n*IC/w; ks=IR/(1/n)**A
    fk=[(lambda v,kk=k: (age if kk==0 else 1)*ks*np.abs(v)**A*np.sign(v)+(lin*IR*v*n if kk==0 else 0)) for k in range(n)]
    du=np.gradient(u,t); v=np.tile(u[0]/n,(n,1)).astype(float); V=np.zeros((n,len(t))); i=np.zeros_like(t)
    for m in range(len(t)):
        F=np.array([fk[k](v[k]) for k in range(n)]).ravel()
        im=(Cs*du[m]+F.sum())/n; i[m]=im; V[:,m]=v.ravel()
        v=v+((im-F)/Cs).reshape(n,1)*dt
    if eps and uadj is not None: i=i+eps*(IC/w)*np.gradient(uadj,t)
    return i
def H(x,k,tt): return 2*np.mean(x*np.exp(-1j*k*w*tt))
def meas(u,i,cal):
    tt=t[sl]; u=u[sl]; i=i[sl]
    U1=H(u,1,tt); I1=H(i,1,tt); ref=abs(I1)*np.cos(np.angle(I1)-np.angle(U1))
    out={'ref':ref}
    for k in (3,5):
        Ik=H(i,k,tt)-1j*k*w*(IC/w)*H(u,k,tt)
        out[f'b{k}']=abs(Ik)*cal.get(f'k{k}',1)
    out['P']=np.mean(u*i)
    return out
def calib(n):
    u=volt(); m=meas(u,nsec(n,u),{})
    return {'k3':m['ref']/m['b3'],'k5':m['ref']/m['b5'],'ref0':m['ref'],'P0':m['P']}
print("== CSV N doan, am o doan 1: H2 (B2-3) ==")
for n in (1,2,4):
    cal=calib(n); row=[]
    for x in (0.5,1.0,2.0):
        u=volt(); m=meas(u,nsec(n,u,lin=x),cal)
        row.append(f"am {x*100:.0f}%: ref {100*(m['ref']/cal['ref0']-1):+.0f}% H2 {m['b3']/m['ref']:.2f}")
    u=volt(); m=meas(u,nsec(n,u,age=3.0),cal)
    row.append(f"lao hoa doan1 x3: ref {100*(m['ref']/cal['ref0']-1):+.0f}% H2 {m['b3']/m['ref']:.2f}")
    print(f"N={n}: "+" | ".join(row))
print("== 1 doan: B2-3 vs B2-5 khi luoi co hai bac 3 va 5 (3% + 2%), quet pha ==")
cal=calib(1); res={'b3h':[],'b5h':[],'b3m':[],'b5m':[]}
for p in np.linspace(0,2*np.pi,8,endpoint=False):
    u=volt(h3=0.03,p3=p,h5=0.02,p5=-p)
    mh=meas(u,nsec(1,u),cal); mm=meas(u,nsec(1,u,lin=0.5),cal)
    res['b3h'].append(mh['b3']/mh['ref']); res['b5h'].append(mh['b5']/mh['ref'])
    res['b3m'].append(mm['b3']/mm['ref']); res['b5m'].append(mm['b5']/mm['ref'])
for k,v in res.items(): print(f"  {k}: {min(v):.2f}-{max(v):.2f}")
print("== 1 doan: nhieu pha ben 5% (pha -120 deg, cung hai bac 3 3%) + hai: H2 khoe ==")
vals=[]
for p in np.linspace(0,2*np.pi,8,endpoint=False):
    u=volt(h3=0.03,p3=p); ua=volt(h3=0.03,p3=p,shift=-2*np.pi/3)
    m=meas(u,nsec(1,u,eps=0.05,uadj=ua),cal); vals.append((m['b3']/m['ref'],m['ref']/cal['ref0']))
print(f"  H2 {min(v[0] for v in vals):.2f}-{max(v[0] for v in vals):.2f}; ref lech {100*(min(v[1] for v in vals)-1):+.0f}..{100*(max(v[1] for v in vals)-1):+.0f}%")
print("== 1 doan: hieu chuan H2 tai luc lap dat (co san nhieu pha ben 5%), roi am 50% ==")
hv=[];mv=[]
for p in np.linspace(0,2*np.pi,8,endpoint=False):
    u=volt(h3=0.03,p3=p); ua=volt(h3=0.03,p3=p,shift=-2*np.pi/3)
    u0=volt(); ua0=volt(shift=-2*np.pi/3)
    m0=meas(u0,nsec(1,u0,eps=0.05,uadj=ua0),cal); base=m0['b3']/m0['ref']
    mh=meas(u,nsec(1,u,eps=0.05,uadj=ua),cal); mm=meas(u,nsec(1,u,lin=0.5,eps=0.05,uadj=ua),cal)
    hv.append(mh['b3']/mh['ref']/base); mv.append(mm['b3']/mm['ref']/base)
print(f"  H2 chuan hoa: khoe {min(hv):.2f}-{max(hv):.2f} | am 50% {min(mv):.2f}-{max(mv):.2f}")
print("== Chi so THD dong tong (y POWERGRID, CIGRE 2026 A3-10267), 1 doan ==")
def thd(i):
    tt=t[sl]; x=i[sl]; I1=abs(H(x,1,tt)); return np.sqrt(sum(abs(H(x,k,tt))**2 for k in (3,5,7)))/I1
for lab,kw in [("khoe",{}),("am 50%",{'lin':0.5}),("am 100%",{'lin':1.0}),("am 400%",{'lin':4.0}),("lao hoa x3",{'age':3.0})]:
    u=volt(); a=thd(nsec(1,u,**kw))
    r=[thd(nsec(1,volt(h3=0.01,p3=p),**kw)) for p in np.linspace(0,2*np.pi,8,endpoint=False)]
    print(f"  {lab}: THD {100*a:.1f}% (luoi sach) | {100*min(r):.1f}-{100*max(r):.1f}% (hai 1%)")
