# Mesin 3D: HDRI prosedural, shader per lokasi, AA tepi, DOF, bloom, ACES.
import numpy as np, moderngl, os
from numpy import sin, cos, pi, exp
HERE=os.path.dirname(os.path.abspath(__file__)); W,H=720,1280
def nm(v): v=np.asarray(v,float); return v/np.linalg.norm(v)
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
# ---------- HDRI ----------
def arah(w,h):
    u,v=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h); a=(u-.5)*2*pi; b=v*pi
    return np.stack([cos(a)*sin(b),cos(b),sin(a)*sin(b)],-1)
def kotak(d,c,w,h,col,s=.06):      # softbox
    c=nm(c); r=nm(np.cross([0,1,.001],c)); u=np.cross(c,r); z=d@c; x=(d@r)/np.maximum(z,.01); y=(d@u)/np.maximum(z,.01)
    m=ss(w+s,w-s,abs(x))*ss(h+s,h-s,abs(y))*(z>0); return m[...,None]*np.array(col)
def bola(d,c,r,col): return ss(cos(r*1.5),cos(r*.8),d@nm(c))[...,None]*np.array(col)
def hdri(n,d):
    y=d[...,1:2]; o=np.zeros(d.shape); rng=np.random.default_rng(4)
    if n=='malam':
        o+=np.array([.020,.030,.075])*(1+.8*y)+.008
        o+=kotak(d,[-.75,.75,.55],.42,.42,[7,4.1,2.1])+kotak(d,[.95,.35,.45],.16,.8,[.7,1.3,4.4])+kotak(d,[.2,.95,-.4],.5,.12,[.5,.7,1.6])
        m=ss(-.02,.22,d[...,2:3]*-1); g=ss(.42,-.08,y); o+=m*g*np.array([.10,.055,.16])
        for i in range(230):
            c=[rng.uniform(-.62,.62),rng.normal(.10,.085),-1]; k=rng.choice(3,p=[.6,.25,.15]); o+=bola(d,c,rng.uniform(.006,.016),np.array([[3.2,1.7,.6],[1.,1.7,3.8],[3.4,.5,.25]][k])*rng.uniform(.25,1))
    if n in('pagi','sore'):
        w=n=='sore'; o+=(np.array([.36,.29,.25]) if not w else np.array([.36,.27,.26]))*(.55+.45*np.clip(y,-1,1))
        o+=kotak(d,[-.8,.45,.35],.55,.75,[6.,4.6,3.1] if not w else [9,5.0,2.6])+kotak(d,[.8,.6,.6],.35,.5,[1.1,1.35,1.8])+kotak(d,[0,1,.1],.6,.4,[1.7,1.6,1.5])
        m=ss(.02,.3,-d[...,2:3]); s=np.array([.62,.86,1.25])*(1-ss(.0,.7,y))+np.array([.25,.52,1.1])*ss(.0,.7,y); s=s*1.25+ss(.25,-.05,y)*np.array([.75,.42,.12])
        tr=np.zeros(y.shape)
        for i in range(70):
            a=rng.uniform(-.8,.8); tr=np.maximum(tr,ss(cos(.09),cos(.05),d@nm([a,rng.uniform(-.25,.13)+.08*sin(a*7),-1]))[...,None])
        s=s*(1-tr)+tr*(np.array([.10,.24,.06])+.35*ss(-.1,.2,y)*np.array([.6,.7,.15])); o=o*(1-m)+s*m; o*=1-.72*ss(.06,-.25,y)
    if n=='jalan':
        o+=np.array([.035,.022,.06])*(1.3+y)
        for z in(-1.6,-.5,.5,1.7): o+=kotak(d,[-.55,1.1,z],.16,.05,[17,9.5,4.2],.03)
        for i in range(60):
            a=rng.uniform(-pi,pi); k=rng.integers(3); o+=bola(d,[cos(a),rng.uniform(-.02,.28),sin(a)],rng.uniform(.02,.07),np.array([[3,1.5,.5],[.4,.9,3.6],[3.,.5,.7]][k])*rng.uniform(.2,.9))
        o+=kotak(d,[.9,.3,.55],.10,.7,[.6,1.1,3.6])
    return o
def kabur(n):
    lo=hdri(n,arah(256,128)).reshape(128,256,3); lo=lo.reshape(64,2,128,2,3).mean((1,3)); d=arah(128,64); w=np.sin((np.arange(64)+.5)/64*pi)[:,None]*np.ones((1,128))
    L=lo.reshape(-1,3); D=d.reshape(-1,3); ww=w.reshape(-1); t=arah(64,32).reshape(-1,3); c=t@D.T; out=[]
    for k in(260,60,18,7): g=np.exp(k*(c-1))*ww; out.append((g@L)/g.sum(1,keepdims=True))
    g=np.clip(c,0,1)*ww; out.append((g@L)/g.sum(1,keepdims=True)); return np.stack(out).reshape(5,32,64,3)
# ---------- GL ----------
VS='#version 330\nin vec2 p;void main(){gl_Position=vec4(p,0,1);}'
LOK={'meja':'','malam':'#define UAP .52\n#define UAPC vec3(.10,.09,.10)\n','pagi':'#define UAP .52\n#define UAPC vec3(.42,.38,.32)\n#define TANAMAN\n','sore':'#define TANAMAN\n','jalan':'#define JALAN\n','makro':'#define MAKRO\n#define UAP .84\n#define UAPC vec3(.5,.45,.38)\n'}
POST='''#version 330
uniform sampler2D A,B1,B2,B3,B4;uniform vec2 R;uniform float FZ,DF,EX,BLM,ACS,VG,FD;out vec4 o;
vec3 aces(vec3 c){c=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777)*c;c=(c*(c+.0245786)-.000090537)/(c*(.983729*c+.432951)+.238081);return clamp(mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602)*c,0.,1.);}
float coc(float t){return clamp(abs(1./FZ-1./t)*DF,0.,.0135);}
void main(){vec2 u=gl_FragCoord.xy/R;vec4 a=texture(A,u);float c0=coc(a.a);vec3 s=a.rgb;float w=1.;
 for(int i=0;i<30;i++){float r=sqrt((float(i)+.5)/30.),g=float(i)*2.39996;vec2 d=vec2(cos(g),sin(g))*r;vec4 b=texture(A,u+d*vec2(R.y/R.x,1.)*max(c0,.0135*step(c0,.0)));float c=coc(b.a);float k=b.a<a.a-.05?smoothstep(r*c0-.0006,r*c0+.0006,c):1.;k*=smoothstep(.0,.0009,c0);vec3 v=min(b.rgb,vec3(14.));s+=v*k;w+=k;}
 vec3 c=s/w;vec3 bl=texture(B1,u).rgb*.36+texture(B2,u).rgb*.3+texture(B3,u).rgb*.2+texture(B4,u).rgb*.14;c+=bl*BLM;
 c*=EX*mix(1.,1.-.42*dot(u-.5,u-.5)*2.,VG);vec3 g=pow(clamp(c,0.,1.),vec3(1./2.2)),f=pow(aces(c*1.42),vec3(1./2.2));c=mix(g,f,ACS);float Y=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(Y),c,1.+.2*ACS);c=mix(c,c*c*(3.-2.*c),.38*ACS);c+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)/255.;o=vec4(c*FD,1);}'''
DOWN='''#version 330
uniform sampler2D A;uniform vec2 R;uniform float TH;out vec4 o;void main(){vec2 u=gl_FragCoord.xy/R;vec3 s=vec3(0);float w=0.;for(int y=-3;y<4;y++)for(int x=-3;x<4;x++){float g=exp(-float(x*x+y*y)*.16);vec3 c=texture(A,u+vec2(x,y)*.75/R).rgb;c=min(c,vec3(18.));float l=max(c.r,max(c.g,c.b));c*=TH>0.?max(l-TH,0.)/max(l,.001):1.;s+=c*g;w+=g;}o=vec4(s/w,1);}'''
class Dunia:
    def __init__(s,w=W,h=H,out=(1080,1920)):
        s.R=(w,h); s.O=out; s.c=c=moderngl.create_standalone_context(backend='egl'); s.src=open(HERE+'/dunia.glsl').read(); s.pr={}; s.env={}
        s.vb=c.buffer(np.array([-1,-1,3,-1,-1,3],'f4')); T=lambda z,n=4:c.texture(z,n,dtype='f2')
        s.t0=T((w,h)); s.t0b=T((w,h)); s.t1=T((w,h)); s.f0=c.framebuffer([s.t0,s.t0b]); s.f1=c.framebuffer([s.t1]); s.bl=[T((w>>k,h>>k)) for k in(1,2,3,5)]; s.bf=[c.framebuffer([t]) for t in s.bl]
        s.of=c.framebuffer([c.texture(out,3)]); s.post=s.mk(POST); s.dn=s.mk(DOWN)
        
        for x in [s.t0,s.t0b,s.t1]+s.bl: x.repeat_x=x.repeat_y=False
        s.t0.filter=(moderngl.NEAREST,)*2
    def mk(s,f): p=s.c.program(vertex_shader=VS,fragment_shader=f); return p,s.c.vertex_array(p,[(s.vb,'2f','p')])
    def prog(s,l,aa):
        k=(l,aa)
        if k not in s.pr: s.pr[k]=s.mk('#version 330\n'+LOK[l]+('#define AA\n' if aa else '')+s.src)
        return s.pr[k]
    def hd(s,n):
        if n not in s.env:
            a=s.c.texture((1024,512),3,hdri(n,arah(1024,512)).astype('f4').tobytes(),dtype='f4'); a.repeat_y=False; b=s.c.texture_array((64,32,5),3,kabur(n).astype('f4').tobytes(),dtype='f4'); b.repeat_y=False; s.env[n]=(a,b)
        return s.env[n]
    def gambar(s,u):
        u=dict(u); lok=u.pop('lok'); e=s.hd(u.pop('hdr')); P=u.pop('post'); IP=np.zeros((120,4),'f4'); IQ=np.zeros((120,4),'f4'); IQ[:,3]=1; ins=u.pop('ins',[])
        for i,(p,q,k,z) in enumerate(ins): IP[i]=(*p,k*10+max(z,0)); IQ[i]=q
        u.update(NN=len(ins),R=s.R,FX=u.get('FX',np.ones(12)))
        for aa in(False,True):
            p,v=s.prog(lok,aa); (s.f1 if aa else s.f0).use(); e[0].use(0); e[1].use(1); s.t0.use(2)
            for n,x in dict(u,E0=0,E1=1,A0=2).items():
                if n in p:
                    if isinstance(x,np.ndarray) and x.ndim==1 and n=='FX': p[n].write(x.astype('f4').tobytes())
                    elif n=='HM': p[n].write(np.asarray(x,'f4').T.tobytes())
                    else: p[n]=tuple(float(a) for a in x) if hasattr(x,'__len__') else x
            if 'IP' in p: p['IP'].write(IP.tobytes()); p['IQ'].write(IQ.tobytes())
            v.render()
        prev=s.t1
        for i,f in enumerate(s.bf):
            f.use(); prev.use(0); q=s.dn[0]; q['A']=0; q['R']=f.size; q['TH']=1.1 if i==0 else 0.; s.dn[1].render(); prev=s.bl[i]
        s.of.use(); s.t1.use(0); q=s.post[0]; q['A']=0
        for i,t in enumerate(s.bl): t.use(i+1); q['B%d'%(i+1)]=i+1
        for n,x in dict(R=s.O,FZ=6.,DF=.05,EX=1.,BLM=.5,ACS=1.,VG=1.,FD=1.,**{}).items(): q[n]=P.get(n,x)
        s.post[1].render(); return np.frombuffer(s.of.read(),np.uint8).reshape(s.O[1],s.O[0],3)[::-1]
