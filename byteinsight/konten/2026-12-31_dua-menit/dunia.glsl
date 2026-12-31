// Dunia 3D prosedural. Semua bentuk = fungsi jarak (SDF), semua bahan = rumus. Tidak ada model, foto, atau tekstur.
uniform vec2 R; uniform vec3 CP,CT; uniform float CF,T;
uniform float FX[12];            // 0 noise 1 bump 2 sss 3 ao 4 roughness 5 fresnel 6 hdri 7 shadow 8 bloom 9 aces 10 fog 11 refleksi
uniform vec3 SD,SC,PL,PC,FC,AMB; uniform float FD,GB;   // matahari, lampu titik, kabut, gobo jendela
uniform sampler2D E0; uniform sampler2DArray E1;        // HDRI tajam + versi kabur per tingkat kasar
uniform mat3 HM; uniform vec3 CB,HL,HR; uniform float BL,MO,BR,LP,SCR,MS,CLK; uniform vec3 MG;
uniform vec3 WALL; uniform float OUT,FRM,FS; bool RF=false; vec3 rO,rD; float rW;
uniform int NN; uniform vec4 IP[120],IQ[120];
#define PI 3.14159265
#define sat(x) clamp(x,0.,1.)
float h1(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float h2(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5453);}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);
 return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),
 mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){return ns(p)*.55+ns(p*2.1+3.)*.29+ns(p*4.3+7.)*.16;}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
float rbox(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float cap(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,d=b-a;return length(q-d*sat(dot(q,d)/dot(d,d)))-r;}
float ell(vec3 p,vec3 r){float a=length(p/r),b=length(p/(r*r));return a*(a-1.)/b;}
float tor(vec3 p,float a,float b){return length(vec2(length(p.xz)-a,p.y))-b;}
float cyl(vec3 p,float r,float h,float e){vec2 d=vec2(length(p.xz)-r+e,abs(p.y)-h+e);return min(max(d.x,d.y),0.)+length(max(d,0.))-e;}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
vec3 qr(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);}
vec3 qi(vec4 q,vec3 v){return qr(vec4(-q.xyz,q.w),v);}
vec2 S2;                          // (jarak, bahan)
void U(float d,float m){if(d<S2.x)S2=vec2(d,m);}
vec3 kepala(vec3 p){return HM*(p-CB-vec3(0,1,0));}
void orang(vec3 p){
 vec3 q=p-CB; float bs=length(q-vec3(0,1.15,.25))-1.75; if(bs>.4){U(bs,2.);return;}
 float b=length(vec3(q.x,q.y-clamp(q.y,.0,.62),q.z*1.18))-mix(.6,.4,sat(q.y/.62)); b*=.85;
 b=smin(b,tor(q-vec3(0,.93,-.08),.34,.12),.08);
 for(int i=0;i<2;i++){float s=i==0?-1.:1.;vec3 H=i==0?HL:HR,A=vec3(.42*s,.66,.0),E=mix(A,H,.5)+vec3(.2*s,-.18,-.06);
  float a=smin(cap(q,A,E,.17),cap(q,E,mix(E,H,.86),.145),.1); b=smin(b,a,.09); U(length(q-H)-.15,3.);}
 U(b,2.);
 vec3 h=HM*(q-vec3(0,1,0)); 
 float f=ell(h-vec3(0,.66,0),vec3(.79,.7,.72)); f=smin(f,length(h-vec3(0,.52,.7))-.05,.09);
 vec3 e=vec3(abs(h.x)-.8,h.y-.6,h.z+.02); f=smin(f,ell(e,vec3(.1,.17,.13)),.05); U(f,3.);
#ifdef JALAN
 float k=ell(h-vec3(0,.72,-.04),vec3(.9,.82,.86)); k=max(k,-ell(h-vec3(0,.72,-.04),vec3(.84,.76,.8))); k=smax(k,-(h.y-.72-.36*h.z)*.94,.05);U(k,12.);
#else
 float k=ell(h-vec3(0,.71,-.05),vec3(.85,.78,.8)); k=smax(k,-(h.y-.69-.5*h.z-.07*h.x-.045*sin(h.x*8.+1.))*.87,.07);
 k=smin(k,cap(h,vec3(.02,1.44,-.1),vec3(.2,1.6,.0),.05),.12); U(k,4.);
#endif
}
float gelas(vec3 p,float s){p/=s;float o=cyl(p-vec3(0,.4,0),.4,.4,.06);if(o>.5)return o*s;o=max(o,-cyl(p-vec3(0,.5,0),.345,.44,.05));
 vec3 k=p-vec3(.42,.4,0);float h=length(vec2(length(k.xy)-.2,k.z))-.055;h=max(h,-(length(p.xz)-.36));return smin(o,h,.04)*s;}
void benda(vec3 p){
#ifdef JALAN
 // skuter
 float bs=length(p-vec3(0,.9,.2))-1.7; if(bs>.4)U(bs,13.); else{
  float a=ell(p-vec3(0,.74,-.62),vec3(.37,.36,.74)); vec3 q=p-vec3(0,.98,.98); q.yz=rot(-.22)*q.yz;
  a=smin(a,rbox(p-vec3(0,.42,.25),vec3(.28,.07,.62),.06),.15); a=smin(a,rbox(q,vec3(.4-.12*smoothstep(-.1,.7,q.y),.6,.05),.05),.12);
  a=smin(a,ell(p-vec3(0,1.52,.92),vec3(.24,.17,.2)),.1); a=smin(a,ell(p-vec3(0,.62,1.36),vec3(.16,.27,.42)),.06); U(a,13.);
  U(rbox(p-vec3(0,1.1,-.6),vec3(.26,.09,.55),.08),14.);
  U(cap(p,vec3(-.58,1.62,.78),vec3(.58,1.62,.78),.05),14.);
  vec3 w=p-vec3(0,.4,p.z>.2?1.4:-.95); U(length(vec2(length(w.yz)-.3,w.x))-.12,14.); U(cyl(w.yxz,.2,.05,.02),5.);
  U(ell(p-vec3(0,1.53,1.1),vec3(.17,.15,.08)),15.);
  U(rbox(p-vec3(0,.78,-1.36),vec3(.2,.05,.03),.02),16.);
  float x=abs(p.x);vec3 m=vec3(x,p.yz); U(smin(cap(m,vec3(.2,1.2,-.3),vec3(.3,1.14,.42),.17),cap(m,vec3(.3,1.14,.42),vec3(.24,.62,.38),.14),.08),17.);
  U(rbox(m-vec3(.24,.55,.46),vec3(.11,.09,.2),.07),18.);
 }
 float z=p.z+T*7.; z=mod(z,7.)-3.5; vec3 l=vec3(p.x+3.1,p.y,z);
 U(max(cap(l,vec3(0),vec3(0,4.6,0),.06),-l.y),14.); U(cap(l,vec3(0,4.6,0),vec3(.9,4.75,0),.05),14.); U(rbox(l-vec3(.95,4.68,0),vec3(.3,.05,.13),.04),19.);
#else
#ifndef MAKRO
 vec3 q=p-vec3(0,.035,.35); if(length(p-vec3(0,.4,.6))<1.5){
 U(rbox(q,vec3(.74,.035,.48),.03),5.); q-=vec3(0,.02,.47); q.yz=rot(LP)*q.yz; U(rbox(q-vec3(0,.44,0),vec3(.74,.45,.022),.02),6.);}else U(length(p-vec3(0,.4,.6))-1.3,5.);
 vec3 g=p-MG; U(gelas(g,.62),7.); U(max(cyl(g-vec3(0,.4,0),.215,.01,.005),0.),8.);
#else
 vec3 g=p-MG; if(MS>.05){U(gelas(g,MS),7.); U(cyl(g-vec3(0,.66*MS,0),.35*max(MS,.02),.012*MS,.001),8.);}
 vec3 k=p-vec3(.62,0,.62); float d=cyl(k-vec3(0,.05,0),.62,.05,.045); d=max(d,-cyl(k-vec3(0,.12,0),.5,.06,.05)); U(d,9.);
 if(length(k)<1.1){float w=.005*sin(k.x*38.)*sin(k.y*41.)*sin(k.z*37.); U(length(k-vec3(-.22,.27,.1))-.225+w,10.);U(length(k-vec3(.25,.27,.12))-.225+w,10.);U(length(k-vec3(.02,.27,-.28))-.225+w,10.);U(length(k-vec3(.02,.6,-.0))-.22+w,10.);}
 vec3 c=p-vec3(-.70,.2,.98); c.xz=rot(.5)*c.xz; U(rbox(c,vec3(.19),.035),11.);
#endif
#ifdef TANAMAN
 vec3 v=p-vec3(-1.45,0,.0); if(length(v-vec3(0,.7,0))<1.3){U(cyl(v-vec3(0,.22,0),.27-.05*(.4-v.y),.22,.04),20.);
  for(int i=0;i<6;i++){float a=float(i)*1.047+.3;vec3 l=v-vec3(0,.4,0);l.xz=rot(a)*l.xz;float s=.75+.25*sin(float(i)*2.4);l/=s;l.y-=1.05*l.x-.95*l.x*l.x-.01;U(max(rbox(l-vec3(.42,.0,0),vec3(.42,.012,.15*sqrt(sat(1.-pow(abs(l.x-.45)/.45,2.)))+.002),.01)*.5*s,-.1),21.);}}else U(length(v-vec3(0,.7,0))-1.1,20.);
#endif
#endif
}
vec2 peta(vec3 p){S2=vec2(1e3,0.);
#ifndef MAKRO
 orang(p);
#endif
 benda(p);return S2;}
float pd(vec3 p){return peta(p).x;}
// notifikasi: 0 chat 1 email 2 rapat 3 laporan
vec3 ukur(float k){return k<.5?vec3(.42,.29,.13):k<1.5?vec3(.44,.3,.06):k<2.5?vec3(.35,.36,.07):k<3.5?vec3(.3,.4,.05):vec3(.27);}
float nsd(vec3 q,float k){vec3 b=ukur(k);if(k<.5){float d=rbox(q-vec3(0,.05,0),b,.12);vec3 e=q-vec3(-.24,-.26,0);e.xy=rot(.6)*e.xy;return smin(d,rbox(e,vec3(.09,.13,.08),.05),.06);}
 float d=rbox(q,b,k<1.5?.045:.05);if(k>1.5&&k<2.5){vec3 r=vec3(abs(q.x)-.16,q.y-.36,q.z);d=min(d,cap(r,vec3(0,-.06,.0),vec3(0,.07,.0),.035));}return d;}
float hit(vec3 ro,vec3 rd,float tm,out int id){id=-1;
 for(int i=0;i<NN;i++){vec4 I=IP[i];float k=floor(I.w/10.),s=I.w-k*10.;if(s<.01)continue;vec3 o=ro-I.xyz;float b=dot(o,rd),r=.62*s,c=dot(o,o)-r*r,h=b*b-c;if(h<0.||(-b<0.&&c>0.))continue;h=sqrt(h);float t=max(-b-h,0.),e=min(-b+h,tm);if(t>tm)continue;
  vec3 lo=qi(IQ[i],o)/s,ld=qi(IQ[i],rd)/s;for(int j=0;j<18&&t<e;j++){float d=nsd(lo+ld*t,k)*s;if(d<.002){tm=t;id=i;break;}t+=d;}}
 return tm;}
float nmin(vec3 p,float r){float m=r;for(int i=0;i<NN;i++){vec4 I=IP[i];float k=floor(I.w/10.),s=I.w-k*10.;vec3 o=p-I.xyz;if(s<.01||dot(o,o)>(r+.6*s)*(r+.6*s))continue;m=min(m,rbox(qi(IQ[i],o)/s,ukur(k),.05)*s);}return m;}
float marc(vec3 ro,vec3 rd,float tm,int n){float t=.02;for(int i=0;i<n;i++){float d=pd(ro+rd*t);if(d<.0009*t+.0004)return t;t+=d*.92;if(t>tm)break;}return tm;}
// Directional shadow (penumbra lembut)
float gobo(vec3 p){if(GB<.5)return 1.;vec3 q=p+SD*((-5.-p.x)/SD.x);vec2 w=vec2(q.z+SD.z/SD.x*5.-.35,q.y+SD.y/SD.x*5.-.72);vec2 a=abs(w);float s=.07;
 float m=smoothstep(1.75+s,1.75-s,a.x)*smoothstep(2.3+s,2.3-s,a.y);m*=smoothstep(.05-s*.5,.05+s,abs(a.x-.0))*smoothstep(.05-s*.5,.05+s,abs(mod(w.y+.75,1.5)-.75));
 return m;}
float bayang(vec3 p,vec3 l,float k){float r=1.,t=.03;for(int i=0;i<34;i++){float d=pd(p+l*t);r=min(r,k*d/t);t+=clamp(d,.025,.35);if(r<.005||t>5.5)break;}
 for(int i=0;i<NN;i++){vec4 I=IP[i];float y=floor(I.w/10.),s=I.w-y*10.;if(s<.01)continue;vec3 o=p-I.xyz;float b=dot(o,l);if(b>0.)continue;float dd=dot(o,o)-b*b;if(dd>.7*s*s)continue;
  vec3 lo=qi(IQ[i],o)/s,ld=qi(IQ[i],l)/s;float u=max(-b-.62*s,.02),e=-b+.62*s;for(int j=0;j<9&&u<e;j++){float d=nsd(lo+ld*u,y)*s;r=min(r,k*d/u);u+=max(d,.03);if(r<.01)break;}}
 r=sat(r);return r*r*(3.-2.*r);}
// Ambient occlusion
float ruang(vec3 p,vec3 n,float dm){float o=0.,s=1.;for(int i=0;i<4;i++){float h=.03+.13*float(i);vec3 q=p+n*h;float d=min(pd(q),dm<1.?q.y:1e3);if(NN>0)d=min(d,nmin(q,h+.02));o+=max(h-d,0.)*s;s*=.72;}return sat(1.-1.75*o);}
// Procedural noise -> warna, kasar, dan tinggi (bump)
float tinggi(vec3 p,float m){
 if(m<1.5)return ns(vec3(p.x*2.6,p.y,p.z*34.))*.0035+ns(vec3(p.x*9.,0,p.z*90.))*.0014;                 // urat kayu
 if(m<2.5){vec3 q=p-CB;float a=atan(q.x,q.z)*22.;return .0075*abs(sin(a+3.1*floor(q.y*26.)*.5))*abs(sin(q.y*81.7));} // rajut
 if(m<3.5)return ns(p*55.)*.0016; if(m<4.5){vec3 h=kepala(p);return .012*ns(vec3(h.x*24.+4.*h.y,h.y*3.,h.z*9.));}
 if(m>6.5&&m<7.5)return ns(p*26.)*.0028+ns(p*7.)*.004; if(m>7.5&&m<8.5)return .004*sin(length(p.xz-MG.xz)*46.-T*5.)*exp(-4.*length(p.xz-MG.xz))+ns(p*20.)*.002;
 if(m>9.5&&m<10.5)return ns(p*vec3(60,22,60))*.009+ns(p*48.)*.007; if(m>8.5&&m<9.5)return ns(p*18.)*.004;
 if(m>20.5&&m<21.5)return ns(p*14.)*.006; if(m>30.5&&m<31.5)return ns(p*30.)*.003; if(m>16.5&&m<18.5)return ns(p*50.)*.004;
 if(m>21.5&&m<22.5)return (ns((p+vec3(0,0,T*7.))*17.)*.005+ns((p+vec3(0,0,T*7.))*46.)*.002)*(1.-.9*smoothstep(.4,.58,fb(vec3(p.x*.55,2.,(p.z+T*7.)*.4)))); if(m>22.5&&m<23.5)return ns(p*9.)*.012; return 0.;}
vec3 bump(vec3 p,vec3 n,float m){if(FX[1]<.01)return n;float e=.004;float h=tinggi(p,m);vec3 g=vec3(tinggi(p+vec3(e,0,0),m),tinggi(p+vec3(0,e,0),m),tinggi(p+vec3(0,0,e),m))-h;g/=e;g-=n*dot(g,n);return normalize(n-g*FX[1]);}
vec3 langit(vec3 d,float r){vec2 u=vec2(atan(d.z,d.x)/(2.*PI)+.5,acos(clamp(d.y,-1.,1.))/PI);float l=r*4.;vec3 b=textureLod(E1,vec3(u,max(floor(l)-1.,0.)),0.).rgb,c=textureLod(E1,vec3(u,min(floor(l),4.)),0.).rgb;if(l<1.)b=textureLod(E0,u,0.).rgb;return mix(b,c,fract(l));}
struct Mt{vec3 a;float r,m,s;vec3 e;float c;};   // albedo, kasar, metal, sss, emisi, lapis bening
float garis(float d,float w){return smoothstep(w+.012,w-.004,abs(d));}
Mt bahan(vec3 p,float m){Mt M=Mt(vec3(.5),.5,0.,0.,vec3(0),0.);float N=FX[0];
 if(m<1.5){float g=fb(vec3(p.x*1.1,3.,p.z*7.+.9*ns(p*1.7)));float f=ns(vec3(p.x*5.,0,p.z*80.));M.a=mix(vec3(.30,.155,.075),mix(vec3(.17,.075,.035),vec3(.46,.26,.13),smoothstep(.2,.8,g))*(.8+.35*f),N);float b=fract(p.x*.42+.13);M.a*=mix(1.,smoothstep(0.,.012,min(b,1.-b)),N*.6);M.r=mix(.4,.2+.42*g+.12*f,FX[4]);}
 else if(m<2.5){M.a=vec3(.02,.075,.66);M.a*=mix(1.,.72+.5*ns(p*9.),N);M.r=.85;M.c=.0;}
 else if(m<3.5){vec3 h=kepala(p);M.a=vec3(.86,.5,.33);M.a*=mix(1.,.93+.14*fb(p*5.),N);M.r=mix(.45,.38+.2*ns(p*8.),FX[4]);M.s=1.;
  if(h.z>.2&&h.y>.05){vec2 q=vec2(abs(h.x),h.y);float bl=smoothstep(.2,.03,length((q-vec2(.47,.47))*vec2(1.,1.25)));M.a=mix(M.a,vec3(.93,.27,.18),bl*.6);
   vec2 e=(q-vec2(.27,.67))/vec2(.082,max(.118*(1.-BL),.014));float d=length(e);float k=smoothstep(1.06,.94,d);M.a=mix(M.a,vec3(.012),k);M.r=mix(M.r,.06,k);M.c=k;M.s*=1.-k;
   vec2 g=vec2(h.x*sign(1.),h.y)-vec2(sign(h.x)*.27-.028,.715);M.e+=vec3(2.6)*smoothstep(.03,.018,length(g))*k*step(BL,.4);
   float by=.875+BR*.03-(q.x-.27)*(BR*.42);M.a=mix(M.a,vec3(.03,.018,.014),smoothstep(.032,.018,abs(h.y-by))*smoothstep(.125,.105,abs(q.x-.27)));
   vec2 z=vec2(h.x,h.y-.4);float my=z.y-MO*(z.x*z.x*4.2-.03);float mm=smoothstep(.024,.013,abs(my))*smoothstep(.13,.115,abs(z.x));
   if(MO<-1.5){mm=smoothstep(1.05,.92,length((z)/vec2(.085,.1)));}M.a=mix(M.a,vec3(.16,.02,.02),mm);M.s*=1.-mm;}}
 else if(m<4.5){M.a=vec3(.022,.014,.012);M.r=.42;}
 else if(m<5.5){M.a=vec3(.62,.63,.66);M.m=1.;M.r=mix(.35,.26+.16*ns(p*40.),FX[4]);}
 else if(m<6.5){M.a=vec3(.5,.51,.54);M.m=1.;M.r=.3;vec3 q=p-vec3(0,.055,.82);q.yz=rot(LP)*q.yz;if(q.z<-.012){M.m=0.;M.a=vec3(.01);M.e=SCR*vec3(.55,.75,1.35)*2.6*step(abs(q.x),.7);}
   else{vec2 l=vec2(q.x,q.y-.46);float s=garis(max(abs(l.x),abs(l.y))-.055,.056);M.e=vec3(.02,.09,1.)*2.4*s*SCR;M.a=mix(M.a,vec3(.05,.12,.9),s);}}
 else if(m<7.5){M.a=vec3(.9,.17,.025);float s=smoothstep(.77,.82,ns(p*52.));M.a=mix(M.a,vec3(.25,.05,.015),s*N*.75);float y=(p.y-MG.y)/(MG.y>-9.?1.:1.);M.r=mix(.3,.1+.32*fb(p*6.),FX[4]);M.c=.6;}
 else if(m<8.5){float d=length(p.xz-MG.xz);float c=fb(vec3(p.xz*9.,T*.12));M.a=mix(vec3(.06,.022,.008),mix(vec3(.05,.018,.006),vec3(.42,.2,.07),smoothstep(.42,.72,c)),N);M.r=.12;M.c=.3;}
 else if(m<9.5){M.a=vec3(.8,.77,.7)*mix(1.,.86+.2*fb(p*7.),N);float s=smoothstep(.72,.76,ns(p*48.));M.a=mix(M.a,vec3(.2,.14,.1),s*N);M.r=mix(.3,.18+.3*ns(p*9.),FX[4]);M.c=.4;}
 else if(m<10.5){float c=smoothstep(.56,.74,ns(p*vec3(60,22,60)));M.a=mix(vec3(.16,.42,.07),mix(vec3(.07,.3,.03),vec3(.8,.78,.7),c),N);M.r=mix(.4,mix(.25,.8,c),FX[4]);M.s=1.4;}
 else if(m<11.5){M.a=vec3(.03,.1,.9);M.e=vec3(.012,.07,1.)*1.6;M.r=.2;}
 else if(m<12.5){vec3 h=kepala(p);float s=smoothstep(.13,.115,abs(h.x));M.a=mix(vec3(.93,.2,.03),vec3(.92),s);M.r=.16;M.c=1.;}
 else if(m<13.5){M.a=vec3(.86,.83,.74);M.r=mix(.25,.14+.2*fb(p*4.),FX[4]);M.c=1.;}
 else if(m<14.5){M.a=vec3(.025);M.r=.5;}
 else if(m<15.5){M.a=vec3(.9);M.e=vec3(1.,.86,.6)*22.;}
 else if(m<16.5){M.e=vec3(1.,.05,.03)*7.;}
 else if(m<17.5){M.a=vec3(.04,.045,.07);M.r=.9;} else if(m<18.5){M.a=vec3(.8);M.r=.6;}
 else if(m<19.5){M.a=vec3(.3);M.e=vec3(1.,.62,.28)*15.;}
 else if(m<20.5){M.a=vec3(.72,.68,.6);M.r=.6;} else if(m<21.5){M.a=mix(vec3(.05,.22,.05),vec3(.1,.36,.07),ns(p*4.));M.r=.35;M.s=.9;}
 else if(m<22.5){float w=smoothstep(.40,.56,fb(vec3(p.x*.55,2.,(p.z+T*7.)*.4)));M.a=vec3(.035,.036,.042)*(.7+.6*ns(vec3(p.x,0,p.z+T*7.)*24.));M.r=mix(.4,mix(.42,.03,w),FX[4]);M.c=w;}
 else {M.a=vec3(.5);M.r=.9;}
 return M;}
Mt nbahan(vec3 q,float k,float gl){Mt M=Mt(vec3(.9),.35,0.,.0,vec3(0),.5);float f=step(ukur(k).z*.55,abs(q.z));
 if(k<.5){vec3 c=gl>.5?vec3(.9,.16,.02):vec3(.03,.12,.95);M.a=c;M.e=c*.16;M.r=.2;M.c=.8;M.s=.3;vec2 d=vec2(q.x,q.y-.05);d.x=abs(d.x)<.085?d.x:abs(d.x)-.17;float o=smoothstep(.062,.05,length(d))*f;M.a=mix(M.a,vec3(1.),o);M.e=mix(M.e,vec3(.7),o);}
 else if(k<1.5){M.a=vec3(.88,.85,.77);M.r=.7;M.c=0.;M.s=.5;float v=q.y-.02+(.0)-abs(q.x)*.62;float l=garis(v+.02,.012)*step(-.02,q.y);l=max(l,garis(q.y+.29-(.44-abs(q.x))*.62,.009)*step(q.y,.0));M.a*=1.-.62*l*f;float s=smoothstep(.085,.075,length(q.xy-vec2(0,-.02)))*f;M.a=mix(M.a,vec3(.95,.16,.02),s);M.e=vec3(.9,.12,.01)*s*.9;}
 else if(k<2.5){float t=step(.17,q.y);M.a=mix(vec3(.9,.88,.82),vec3(.95,.17,.02),t);M.r=.45;vec2 g=vec2(q.x,q.y+.08);vec2 c=mod(g+vec2(.07),.14)-.07;float o=step(max(abs(c.x),abs(c.y)),.045)*step(abs(g.x),.27)*step(abs(g.y),.2)*f*(1.-t);vec2 id=floor((g+.07)/.14);M.a=mix(M.a,id==vec2(1,0)?vec3(.05,.13,.95):vec3(.5,.48,.45),o);M.e=vec3(.05,.13,.95)*o*(id==vec2(1,0)?1.4:0.);}
 else if(k>3.5){M.a=vec3(.03,.1,.9);M.e=vec3(.012,.07,1.)*1.5;M.r=.15;}
 else{M.a=vec3(.9,.88,.82);M.r=.65;float y=q.y;float o=step(abs(mod(y+.04,.11)-.055),.016)*step(abs(q.x+.03*step(0.,sin(floor(y/.11)*7.))),.2)*step(abs(y+.06),.24)*f;M.a=mix(M.a,vec3(.35,.34,.33),o);float t=step(abs(y-.28),.04)*step(abs(q.x+.08),.13)*f;M.a=mix(M.a,vec3(.03,.12,.95),t);}
 return M;}
// Fresnel (Schlick) + GGX
vec3 fres(vec3 f0,float c){return f0+(1.-f0)*pow(1.-c,5.);}
float ggx(vec3 n,vec3 v,vec3 l,float r){vec3 h=normalize(v+l);float a=max(r*r,.003),nh=sat(dot(n,h)),nl=sat(dot(n,l)),nv=sat(dot(n,v))+1e-3;float d=nh*nh*(a*a-1.)+1.;float D=a*a/(PI*d*d),k=(r+1.)*(r+1.)/8.;return min(D/(4.*(nl*(1.-k)+k)*(nv*(1.-k)+k)),40.);}
vec3 lampu(vec3 p,vec3 n,vec3 v,Mt M,vec3 l,vec3 c,float sh,float tebal){float nl=dot(n,l);vec3 f0=mix(vec3(.04),M.a,M.m);
 
#ifdef JALAN
 M.s*=.45;
#endif
 vec3 w=vec3(.55,.24,.14)*M.s*FX[2];vec3 d=clamp((vec3(nl)+w)/(1.+w),0.,1.);vec3 dl=mix(d*sh,d*mix(vec3(sh),pow(vec3(sh+.0001),vec3(.45,.8,1.)),.7),sat(M.s*FX[2]));
 vec3 o=M.a*(1.-M.m)*dl;                                                                                 // difus + SSS
 vec3 tr=exp(-tebal*vec3(3.,8.,13.))*pow(sat(dot(v,-normalize(l+n*.35))*.6+.4),2.)*M.s*FX[2]; o+=tr*mix(M.a,vec3(1.,.35,.2)*M.a*2.,.5)*.8;
 o+=fres(f0,sat(dot(normalize(v+l),v)))*ggx(n,v,l,M.r)*sat(nl)*sh*.8; if(M.c>0.)o+=.05*M.c*ggx(n,v,l,.09)*sat(nl)*sh;
 return o*c;}
vec3 warna(vec3 p,vec3 rd,vec3 n,Mt M,float dm,bool murah){
 vec3 v=-rd;float nv=sat(dot(n,v)),ao=murah?1.:mix(1.,ruang(p,n,dm),FX[3]);vec3 q=p+n*.012;
 float sh=murah?.8:bayang(q,SD,9.);sh=mix(1.,sh,FX[7])*mix(1.,gobo(p),FX[7]);
 float tb=(M.s>.01&&!murah)?sat(.24+min(pd(p+SD*.24-n*.03),.0)*-1.-max(pd(p+SD*.24-n*.03),0.)):.3;tb=max(tb,0.);
 vec3 f0=mix(vec3(.04),M.a,M.m),c=lampu(p,n,v,M,SD,SC,sh,tb);
 vec3 dl=PL-p;float d2=dot(dl,dl);if(PC.x+PC.z>0.)c+=lampu(p,n,v,M,normalize(dl),PC/(d2+.25),1.,.3)*mix(1.,ao,.5);
#ifdef JALAN
 for(int i=-1;i<2;i++){vec3 L=vec3(-2.15,4.5,-3.5+3.5+7.*(float(i))-mod(T*7.,7.)+3.5);vec3 e=L-p;float r2=dot(e,e);c+=lampu(p,n,v,M,normalize(e),vec3(1.,.58,.27)*17./(r2+1.),1.,.3)*ao;}
 vec3 e=p-vec3(0,1.5,1.2);float sp=smoothstep(.72,.98,dot(normalize(e),normalize(vec3(0,-.28,1.))));if(e.z>0.)c+=M.a*vec3(1.,.85,.6)*sp*26./(dot(e,e)+1.)*sat(dot(n,-normalize(e))+.05);
#endif
 vec3 ir=mix(AMB,langit(n,1.),FX[6]);c+=M.a*(1.-M.m)*ir*ao*(1.+M.s*FX[2]*vec3(.22,.04,0.));               // HDRI difus
 vec3 r=reflect(rd,n);vec4 C=M.r*vec4(-1,-.0275,-.572,.022)+vec4(1,.0425,1.04,-.04);float a4=min(C.x*C.x,exp2(-9.28*nv))*C.x+C.y;vec2 AB=vec2(-1.04,1.04)*a4+C.zw;
 float so=sat(pow(nv+ao,exp2(-16.*M.r-1.))-1.+ao);
 c+=langit(r,M.r*.95)*(f0*AB.x+AB.y)*so*FX[6];if(M.c>0.)c+=langit(r,.05)*M.c*(.04+.96*pow(1.-nv,5.))*so*FX[6];   // HDRI spekular
 c+=FX[5]*pow(1.-nv,3.2)*(.25+.75*sat(n.y*.5+.5))*langit(normalize(n+rd*.35),.8)*ao*.75*(1.-M.m);              // Fresnel rim
 return c+M.e*mix(.35,1.,FX[8]);}
vec3 nrm(vec3 p,float t){vec2 e=vec2(1,-1)*.0007*max(1.,t*.25);return normalize(e.xyy*pd(p+e.xyy)+e.yyx*pd(p+e.yyx)+e.yxy*pd(p+e.yxy)+e.xxx*pd(p+e.xxx));}
vec3 latar(vec3 ro,vec3 rd,out float t){
#ifdef JALAN
 vec3 c=vec3(0);t=60.;vec3 sky=mix(vec3(.16,.09,.16),vec3(.012,.016,.05),sat(rd.y*2.4))*.8;c=sky;
 for(int i=2;i>=0;i--){float X=-5.5-float(i)*5.5;float u=(X-ro.x)/rd.x;if(u<0.)continue;vec3 p=ro+rd*u;float z=p.z+T*7.+float(i)*37.;float w=2.6+float(i)*.9;float id=floor(z/w);float H=2.8+float(i)*2.1+4.6*h2(vec2(id,float(i)*7.));if(p.y>H||p.y<0.)continue;
  vec3 b=vec3(.03,.028,.045)*(.6+.8*h2(vec2(id,3.)));vec2 g=vec2(fract(z/w)*4.,p.y*1.7);vec2 gi=floor(g),gf=fract(g);float on=step(.52,h2(gi+vec2(id*13.,float(i)*5.)));float a=smoothstep(.2,.26,gf.x)*smoothstep(.8,.74,gf.x)*smoothstep(.22,.3,gf.y)*smoothstep(.8,.72,gf.y);
  vec3 wc=mix(vec3(1.,.6,.25),vec3(.45,.65,1.),step(.72,h2(gi+id)));b+=wc*on*a*1.15;
  if(i==0&&p.y<1.25){float s=step(.25,h2(vec2(id,9.)));vec3 nc=h2(vec2(id,4.))>.5?vec3(1.,.28,.08):vec3(.1,.3,1.);b+=nc*s*(1.9*smoothstep(.09,.05,abs(p.y-1.08))+.5*step(p.y,.9)*step(.1,fract(z/w))*step(fract(z/w),.9));}
  float f=1.-exp(-FD*u);c=mix(b,FC,f*FX[10]);t=u;}
 return c;
#else
 t=(-3.6-ro.z)/rd.z;if(t<0.){t=30.;return langit(rd,.3);}vec3 p=ro+rd*t;vec3 n=vec3(0,0,1);
 Mt M=bahan(p,23.);M.a=WALL;M.a*=mix(1.,.9+.2*fb(p*1.3),FX[0]);
 vec2 w=p.xy-vec2(.75,3.05),a=abs(w);float in_=max(a.x-1.25,a.y-1.35);
 if(in_<0.&&min(abs(w.x),abs(w.y-.0))>.035){t=30.;return langit(rd,.08)*OUT;}
 if(in_<.09)M.a=vec3(.75,.72,.66)*FRM;
 vec2 k=p.xy-vec2(-1.22,2.95);float kd=length(k);
 if(kd<.46&&CLK>-1.){M.a=vec3(.9,.88,.82);M.r=.3;if(kd>.41)M.a=vec3(.04);float an=atan(k.x,k.y);if(kd>.32&&kd<.37&&abs(fract(an/PI*6.+.5)-.5)<.07)M.a=vec3(.05);
  vec2 d1=rot(CLK)*k,d2=rot(CLK/12.)*k;if(abs(d1.x)<.014&&d1.y>-.05&&d1.y<.33)M.a=vec3(.04);if(abs(d2.x)<.02&&d2.y>-.05&&d2.y<.2)M.a=vec3(.04);if(kd<.035)M.a=vec3(.9,.17,.02);}
 else M.a*=1.-.35*smoothstep(.62,.44,length(k+vec2(.05,.06)))*step(-1.,CLK);
 vec3 c=warna(p,rd,n,M,2.,true)*mix(.6,1.,GB);return c;
#endif
}
// satu sinar: benda, notifikasi, lalu latar
vec3 sinar(vec3 ro,vec3 rd,bool murah,out float t,out float id){
 float tl;vec3 bg=latar(ro,rd,tl);float tm=min(tl,26.),tg=1e3;
#ifdef JALAN
 if(rd.y<0.)tg=-ro.y/rd.y;
#else
 if(rd.y<0.){tg=-ro.y/rd.y;if((ro+rd*tg).z<-.62)tg=1e3;}
#endif
 tm=min(tm,tg);int ni;float tn=hit(ro,rd,tm,ni);t=marc(ro,rd,tn,murah?46:88);vec3 c;id=0.;
 if(t<tn-.0001){vec3 p=ro+rd*t;float m=peta(p).y;id=m;vec3 n=bump(p,nrm(p,t),m);c=warna(p,rd,n,bahan(p,m),2.,murah);}
 else if(ni>=0){t=tn;vec3 p=ro+rd*t;vec4 I=IP[ni];float k=floor(I.w/10.),s=I.w-k*10.;id=30.+float(ni);vec3 q=qi(IQ[ni],p-I.xyz)/s;vec2 e=vec2(1,-1)*.002;vec3 n=normalize(e.xyy*nsd(q+e.xyy,k)+e.yyx*nsd(q+e.yyx,k)+e.yxy*nsd(q+e.yxy,k)+e.xxx*nsd(q+e.xxx,k));n=qr(IQ[ni],n);c=warna(p,rd,n,nbahan(q,k,mod(float(ni),7.)<1.&&NN>12?1.:0.),2.,murah);}
 else if(tg<tl&&tg<1e2){t=tg;id=1.;vec3 p=ro+rd*t;vec3 n=vec3(0,1,0);
#ifdef JALAN
  float m=22.;if(p.x<-2.7){m=23.;}Mt M=bahan(p,m);if(m>22.5)M.a=vec3(.13,.12,.12)*(.8+.4*step(.03,fract((p.z+T*7.)*.8)));else{float z=mod(p.z+T*7.,4.);if(abs(p.x-1.9)<.07&&z<2.2){M.a=vec3(.6);}}
#else
  float m=1.;Mt M=bahan(p,m);
#endif
  if(murah){c=M.a*.2;}else{vec3 b=bump(p,n,m);
   // Planar reflection
   float fr=.04+.96*pow(1.-sat(dot(-rd,n)),5.);float w=FX[11]*sat(1.-M.r*1.55)*(fr*1.2+.045)*
#ifdef JALAN
    7.;
#else
    3.2;
#endif
   Mt K=M;c=warna(p,rd,b,K,0.,false);if(w>.004){vec3 rr=reflect(rd,normalize(mix(n,b,.45)));RF=true;rO=p+n*.01;rD=rr;rW=w;}
  }}
 else{c=bg;t=tl;id=99.;
#ifdef JALAN
  return c;
#endif
 }
 c=mix(c,FC,(1.-exp(-FD*max(t-FS,0.)))*FX[10]);  // Distance fog
 return c;}

#ifdef AA
uniform sampler2D A0;
#endif
layout(location=0) out vec4 O; layout(location=1) out vec4 O2;
vec4 tembak(vec2 fc,out float id){vec2 u=(2.*fc-R)/R.y;vec3 f=normalize(CT-CP),r=normalize(cross(f,vec3(0,1,0))),q=cross(r,f);vec3 rd=normalize(u.x*r+u.y*q+CF*f);float t;RF=false;vec3 c=sinar(CP,rd,false,t,id);
 if(RF){vec3 o=rO,d=rD;float w=rW,a,b;c+=min(sinar(o,d,true,a,b),vec3(6.))*w;}
#ifdef UAP
 // uap: noise yang naik pelan
 {float z=MG.z,k=(z-CP.z)/rd.z;vec3 p=CP+rd*k;vec2 h=vec2(p.x-MG.x,p.y-MG.y-UAP);if(k>0.&&k<t+1.&&h.y>0.&&h.y<1.9){h.x+=.16*(ns(vec3(h.y*1.6-T*.7,T*.25,3.))-.5)*h.y*2.;float a=fb(vec3(h.x*4.5,h.y*2.2-T*1.1,T*.3));a=smoothstep(.36,.8,a)*exp(-pow(h.x/(.13+.17*h.y),2.))*smoothstep(0.,.18,h.y)*smoothstep(1.9,.5,h.y);c+=a*UAPC*FX[0]*MS;}}
#endif
#ifndef JALAN
 if(GB>.5){float a=0.;for(int i=0;i<10;i++){vec3 p=CP+rd*(min(t,11.)*(float(i)+.5)/10.);a+=gobo(p)*smoothstep(-.3,.6,p.y);}c+=SC*a/10.*.011*FX[10]*FX[7];}
#endif
 return vec4(max(c,0.),t);}
void main(){vec2 fc=gl_FragCoord.xy;float id;
#ifdef AA
 ivec2 q=ivec2(fc);vec4 a=texelFetch(A0,q,0);vec3 lo=a.rgb,hi=a.rgb;for(int i=0;i<4;i++){vec3 b=texelFetch(A0,clamp(q+ivec2(i<2?i*2-1:0,i>1?i*2-5:0),ivec2(0),ivec2(R)-1),0).rgb;lo=min(lo,b);hi=max(hi,b);}
 vec3 e=(hi-lo)/(hi+lo+.12);O2=vec4(0);if(max(e.r,max(e.g,e.b))<.17){O=a;return;}
 vec3 s=a.rgb/(1.+dot(a.rgb,vec3(.33)));for(int i=0;i<3;i++){vec2 j=i==0?vec2(.37,.12):i==1?vec2(-.12,-.37):vec2(-.3,.32);vec3 b=tembak(fc+j,id).rgb;s+=b/(1.+dot(b,vec3(.33)));}s*=.25;O=vec4(s/max(1.-dot(s,vec3(.33)),.02),a.a);
#else
 O=tembak(fc,id);O2=vec4(id);
#endif
}
