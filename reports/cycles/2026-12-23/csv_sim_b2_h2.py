import numpy as np
f=50; w=2*np.pi*f; N=4000; T=1/f
t=np.arange(0,8*T,T/N)  # 8 cycles, use last 2
Um=1.0; IC=1.0; IR=0.12  # mA peak
def harm(x,n,tt):
    c=np.exp(-1j*n*w*tt); return 2*np.mean(x*c)
def analyse(u,i,tt,cal):
    # reference-voltage method: in-phase fundamental
    U1=harm(u,1,tt); I1=harm(i,1,tt)
    Ir_ref=abs(I1)*np.cos(np.angle(I1)-np.angle(U1))
    # B2: I3 of current minus capacitive I3 from U3 (ideal probe), Ctot known
    U3=harm(u,3,tt); I3=harm(i,3,tt)
    Ic3=1j*3*w*cal['C']*U3
    Ir3=abs(I3-Ic3)
    return Ir_ref, Ir3*cal['k3']
def single(alpha=8,h3=0.0,ph=0.0,lin=0.0,alpha_eff=None,age=1.0):
    u=Um*(np.sin(w*t)+h3*np.sin(3*w*t+ph))
    C=IC/(w*Um); a=alpha if alpha_eff is None else alpha_eff
    k=age*IR/Um**a
    du=np.gradient(u,t)
    i=C*du+k*np.abs(u)**a*np.sign(u)+lin*IR*u/Um
    return u,i,C
def two(alpha=8,h3=0.0,ph=0.0,lin1=0.0,scaleR1=1.0):
    u=Um*(np.sin(w*t)+h3*np.sin(3*w*t+ph))
    Cs=2*IC/(w*Um)  # each section, series -> total C = Cs/2
    ks=IR/(Um/2)**alpha
    f1=lambda v: scaleR1*ks*np.abs(v)**alpha*np.sign(v)+lin1*IR*v/(Um/2)
    f2=lambda v: ks*np.abs(v)**alpha*np.sign(v)
    du=np.gradient(u,t); dt=t[1]-t[0]
    v1=np.zeros_like(t); v1[0]=u[0]/2
    for n in range(len(t)-1):
        d=(Cs*du[n]+f2(u[n]-v1[n])-f1(v1[n]))/(2*Cs)
        v1[n+1]=v1[n]+d*dt
    i=Cs*np.gradient(v1,t)+f1(v1)
    return u,i,Cs/2,v1
sl=slice(-2*N,None)
def calib(fun,**kw):
    u,i,C=fun(**kw)[:3]
    tt=t[sl]; ref,_=analyse(u[sl],i[sl],tt,{'C':C,'k3':1})
    _,r3=analyse(u[sl],i[sl],tt,{'C':C,'k3':1})
    return {'C':C,'k3':ref/r3},ref
def run(fun,cal,ref0,**kw):
    u,i,C=fun(**kw)[:3]; tt=t[sl]
    r,b=analyse(u[sl],i[sl],tt,cal)
    return 100*(r/ref0-1),100*(b/ref0-1),b/r
print("== H2 ratio vs alpha (single section), linear leak 100% vs ageing x2 ==")
for a in [5,8,12,20,30]:
    cal,ref0=calib(single,alpha=a)
    _,_,rl=run(single,cal,ref0,alpha=a,lin=1.0)
    # ageing x2: scale k by 2 -> emulate via lin=0, IR doubled
    u,i2,C=single(alpha=a,age=2.0)
    r,b=analyse(u[sl],i2[sl],t[sl],cal)
    print(f"alpha={a:2d}: H2 moisture100%={rl:.2f}  H2 ageing x2={b/r:.2f}")
print("== healthy, 3rd harmonic 0-5% all phases (alpha 8) : H2 range ==")
cal,ref0=calib(single,alpha=8)
for h in [0.01,0.03,0.05]:
    vals=[run(single,cal,ref0,alpha=8,h3=h,ph=p)[2] for p in np.linspace(0,2*np.pi,12,endpoint=False)]
    vm=[run(single,cal,ref0,alpha=8,h3=h,ph=p,lin=0.5)[2] for p in np.linspace(0,2*np.pi,12,endpoint=False)]
    print(f"h3={h*100:.0f}%: healthy H2 {min(vals):.2f}-{max(vals):.2f} | moisture50% H2 {min(vm):.2f}-{max(vm):.2f}")
print("== two-section arrester, moisture in section 1 (linear branch x * IR) ==")
cal2,ref2=calib(two,alpha=8)
calS,refS=calib(single,alpha=8)
for x in [0.5,1,2,4]:
    r,b,h=run(two,cal2,ref2,alpha=8,lin1=x)
    rs,bs,hs=run(single,calS,refS,alpha=8,lin=x)
    u,i,C,v1=two(alpha=8,lin1=x)
    vshare=np.max(np.abs(v1[sl]))/np.max(np.abs(u[sl]))
    print(f"leak={x*100:.0f}%: 2-sec ref {r:+.0f}% B2 {b:+.0f}% H2 {h:.2f} (V share sec1 {vshare:.3f}) | 1-sec ref {rs:+.0f}% B2 {bs:+.0f}% H2 {hs:.2f}")
