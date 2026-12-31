# fisika longsoran notifikasi (MuJoCo) -> bahan/dua-menit/longsor.npz
import mujoco,numpy as np,os
rng=np.random.default_rng(8); N=112; B=[(.42,.30,.13),(.44,.30,.06),(.35,.36,.07)]; k=rng.choice(3,N,p=[.5,.36,.14]); s=rng.uniform(1.0,1.22,N)
g=''.join(f'<body name="b{i}" pos="{(i%10)*3-15} {20+i//10*2} 30"><freejoint/><geom type="box" size="{B[k[i]][0]*s[i]:.3f} {B[k[i]][1]*s[i]:.3f} {B[k[i]][2]*s[i]:.3f}" density="300"/></body>' for i in range(N))
x=f'''<mujoco><option gravity="0 -9.8 0" timestep=".004"/><default><geom friction=".6 .01 .001" solref=".01 1"/></default><worldbody>
<geom type="box" size="6 .5 1.75" pos="0 -.5 1.15"/><geom type="box" size="6 .1 2" pos="0 -.6 -2"/><geom type="ellipsoid" size=".84 .78 .8" pos="0 1.68 -1.03"/><geom type="capsule" fromto="0 .1 -1 0 .8 -1" size=".6"/>
<geom type="box" size=".78 .47 .05" pos="0 .5 .7"/><geom type="box" size=".1 9 6" pos="-2.35 9 0"/><geom type="box" size=".1 9 6" pos="2.35 9 0"/><geom type="box" size="6 9 .1" pos="0 9 -2.7"/><geom type="box" size="6 9 .1" pos="0 9 1.75"/>{g}</worldbody></mujoco>'''
m=mujoco.MjModel.from_xml_string(x); d=mujoco.MjData(m); T=11.0; spawn=np.sort(np.concatenate([rng.uniform(-.9,3,40),rng.uniform(3,9.0,N-40)])); P=[];Q=[]; done=np.zeros(N,bool)
adr=[m.jnt_qposadr[m.body(f'b{i}').jntadr[0]] for i in range(N)]; dof=[m.jnt_dofadr[m.body(f'b{i}').jntadr[0]] for i in range(N)]; t=-.9; nf=0
while nf<int(T*30):
    for i in np.where(~done)[0]:
        a=adr[i]
        if spawn[i]<=t: done[i]=True; q=rng.normal(size=4)*[1,.5,.5,.5]; q/=np.linalg.norm(q); d.qpos[a:a+7]=[rng.uniform(-1.7,1.7),5.6+rng.uniform(0,.8),rng.uniform(-1.7,1.0),*q]; d.qvel[dof[i]:dof[i]+6]=[rng.normal()*.6,-3.5,rng.normal()*.4,*rng.normal(size=3)*2.5]
        else: d.qvel[dof[i]:dof[i]+6]=0; d.qpos[a:a+3]=[(i%10)*3-15,20+i//10*2,30]
    mujoco.mj_step(m,d); t+=.004
    if t>=nf/30: P.append([d.qpos[a:a+3].copy() for a in adr]); Q.append([d.qpos[a+3:a+7][[1,2,3,0]].copy() for a in adr]); nf+=1
o=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../bahan/dua-menit'); os.makedirs(o,exist_ok=True); np.savez(o+'/longsor.npz',p=np.array(P,'f4'),q=np.array(Q,'f4'),k=k,s=s); print(np.array(P).shape,'maks y',np.sort(np.array(P)[-1][:,1])[-5:])
