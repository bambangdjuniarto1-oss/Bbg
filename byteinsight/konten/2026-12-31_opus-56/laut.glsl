precision highp float;
uniform vec2 R; uniform float T, D;          // resolusi, waktu, senja 0..1
#define ROT(a) mat2(cos(a),-sin(a),sin(a),cos(a))
float hash(vec2 p){ return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5453); }
float noise(vec2 p){ vec2 i=floor(p),f=fract(p); f*=f*(3.-2.*f);
  return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y); }
float fbm(vec2 p){ float s=0.,a=.5; for(int i=0;i<4;i++){ s+=a*noise(p); p=ROT(.6)*p*2.03; a*=.5; } return s; }
// ombak: tumpukan gelombang berpuncak tajam, arahnya diputar tiap lapis
float ombak(vec2 p, int n){ float h=0.,a=.42,f=.42,s=.9,ang=.4; vec2 w=vec2(0);
  for(int i=0;i<14;i++){ if(i>=n) break; vec2 d=vec2(sin(ang),cos(ang));
    float x=dot(p+w,d)*f+T*s, g=exp(sin(x)-1.); h+=a*g; w-=d*g*cos(x)*a*.55; ang+=2.13; f*=1.36; s*=1.12; a*=.74; }
  return h-.62; }
vec3 normal(vec2 p,float e){ float h=ombak(p,14); return normalize(vec3(h-ombak(p+vec2(e,0),14),e,h-ombak(p+vec2(0,e),14))); }
vec3 sunDir(){ return normalize(vec3(.25,mix(.115,.02,D),1.)); }
vec3 langit(vec3 d){ float y=max(d.y,0.); vec3 s=sunDir(); float m=max(dot(d,s),0.);
  vec3 lo=mix(vec3(1.,.42,.16),vec3(.62,.16,.2),D), mi=mix(vec3(.48,.34,.52),vec3(.13,.1,.3),D), hi=mix(vec3(.05,.13,.42),vec3(.008,.015,.07),D);
  vec3 c=mix(lo,mi,smoothstep(0.,.2,y)); c=mix(c,hi,smoothstep(.1,.72,y));
  vec2 q=d.xz/(d.y+.12); float cl=smoothstep(.5,.86,fbm(q*vec2(.5,1.5)+T*.02)); c=mix(c,mix(vec3(1.,.5,.32),vec3(.3,.1,.2),D),cl*.5*smoothstep(.0,.18,y)*smoothstep(.75,.25,y));
  c+=vec3(1.,.5,.2)*pow(m,14.)*.42*(1.-.5*D)+vec3(1.,.75,.45)*pow(m,220.)*1.1+vec3(1.,.86,.6)*smoothstep(.9988,.9992,dot(d,s))*5.*(1.-D*.6);
  float st=step(.9975,hash(floor(d.xy/max(d.z,.1)*170.))); c+=st*D*smoothstep(.2,.5,y)*.7; return c; }
vec3 kp; mat3 km;
float kotak(vec3 o,vec3 d,out vec3 n){ o=(o-kp)*km; d=d*km; vec3 m=1./d,k=abs(m)*.62,a=-m*o-k,b=-m*o+k; float N=max(max(a.x,a.y),a.z),F=min(min(b.x,b.y),b.z);
  if(N>F||F<0.) return -1.; n=km*(-sign(d)*step(a.yzx,a.xyz)*step(a.zxy,a.xyz)); return N; }
vec3 warnaKubus(vec3 d,vec3 n){ vec3 s=sunDir(),b=vec3(.012,.07,1.); float df=max(dot(n,s),0.),rim=pow(1.-max(dot(-d,n),0.),3.);
  return b*(.5+.25*n.y)+b*vec3(3.,2.,1.)*df*.55+langit(reflect(d,n)*vec3(1,sign(reflect(d,n).y),1))*(.07+.5*rim); }
void main(){
  vec2 uv=(gl_FragCoord.xy-.5*R)/R.x; float dz=T*.09;
  vec3 ro=vec3(sin(T*.11)*.5,1.5+.08*sin(T*.7),-6.2+dz), ta=vec3(.1,1.15,3.); vec3 f=normalize(ta-ro),r=normalize(cross(vec3(0,1,0),f)),u=cross(f,r);
  r=normalize(r+u*.012*sin(T*.5)); vec3 rd=normalize(f*1.35+r*uv.x+u*uv.y);
  float h0=ombak(vec2(0),4); kp=vec3(0,h0+.62+.05*sin(T*1.3),0);
  float a=.62+T*.13,b=.11*sin(T*.9)+.05,c=.1*cos(T*.75); km=mat3(cos(a),0,sin(a),0,1,0,-sin(a),0,cos(a))*mat3(1,0,0,0,cos(b),-sin(b),0,sin(b),cos(b))*mat3(cos(c),-sin(c),0,sin(c),cos(c),0,0,0,1);
  vec3 col=langit(rd),n; float tc=kotak(ro,rd,n),tw=-1.;
  if(rd.y<-.002){ float t=(ro.y-.75)/-rd.y,te=(ro.y+.7)/-rd.y; for(int i=0;i<56;i++){ vec3 p=ro+rd*t; float d=p.y-ombak(p.xz,7); if(d<.004*t){ tw=t; break; } t+=max(d*.62,.004*t); if(t>te||t>140.) { tw=min(t,140.); break; } } if(tw<0.) tw=t; }
  if(tc>0.&&(tw<0.||tc<tw)) col=warnaKubus(rd,n);
  else if(tw>0.){ vec3 p=ro+rd*tw; vec3 nn=normal(p.xz,.006+.0035*tw); nn=normalize(mix(nn,vec3(0,1,0),clamp(tw/70.,0.,.82)));
    vec3 rr=reflect(rd,nn); rr.y=abs(rr.y)+.01; rr=normalize(rr); vec3 m; float k=kotak(p,rr,m); vec3 rf=k>0.?warnaKubus(rr,m):langit(rr);
    float fr=.03+.97*pow(1.-max(dot(nn,-rd),0.),5.); vec3 dp=mix(vec3(.012,.07,.15),vec3(.005,.015,.05),D);
    float ss=smoothstep(-.1,.75,p.y+.2); col=dp+ss*mix(vec3(.03,.16,.2),vec3(.01,.03,.08),D)*.7+rf*fr;
    float ds=length(p.xz-kp.xz); col+=vec3(.01,.06,.7)*exp(-ds*1.5)*.5;                // cahaya biru di sekitar kubus
    col+=vec3(1.,.55,.25)*pow(max(dot(rr,sunDir()),0.),260.)*3.*(1.-D*.5); col=mix(col,langit(normalize(vec3(rd.x,.015,rd.z))),smoothstep(22.,120.,tw)); }
  col*=.66; col=(col*(2.51*col+.03))/(col*(2.43*col+.59)+.14); col=pow(clamp(col,0.,1.),vec3(1./2.2)); col*=1.-.32*dot(uv,uv);
  gl_FragColor=vec4(col,1);
}
