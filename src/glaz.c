// piaskowcowy glaz w lesie, czarno-biale, 5 rodzajow swiatla. Wlasny render.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{float x,y,z;}V;
static inline V v(float x,float y,float z){return(V){x,y,z};}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V norm(V a){return mul(a,1/sqrtf(dot(a,a)+1e-12f));}
static inline V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float ss(float a,float b,float x){float t=cl((x-a)/(b-a),0,1);return t*t*(3-2*t);}
static inline float mx(float a,float b,float t){return a+(b-a)*t;}
static inline float hs(int x,int y,int z){unsigned h=x*374761393u+y*668265263u+z*1610612741u+z*1274126177u;h=(h^(h>>13))*1274126177u;h^=h>>16;return(h&0xffffff)/16777215.f;}
static float ns(float x,float y,float z){float fx=floorf(x),fy=floorf(y),fz=floorf(z);int X=fx,Y=fy,Z=fz;x-=fx;y-=fy;z-=fz;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);
 float a=hs(X,Y,Z),b=hs(X+1,Y,Z),c=hs(X,Y+1,Z),d=hs(X+1,Y+1,Z),e=hs(X,Y,Z+1),f=hs(X+1,Y,Z+1),g=hs(X,Y+1,Z+1),h=hs(X+1,Y+1,Z+1);
 float p=a+(b-a)*x,q=c+(d-c)*x,r=e+(f-e)*x,s=g+(h-g)*x;p+=(q-p)*y;r+=(s-r)*y;return p+(r-p)*z;}
static float fbm(V p,int o){float a=.5f,s=0;for(int i=0;i<o;i++){s+=a*ns(p.x,p.y,p.z);p=v(p.x*2.03f+7.1f,p.y*2.01f+3.3f,p.z*2.02f+1.7f);a*=.5f;}return s;}
static float smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h);}
static float smax(float a,float b,float k){return -smin(-a,-b,k);}
// skora slonia: szczeliny miedzy komorkami
static float vor(V p){int X=floorf(p.x),Y=floorf(p.y),Z=floorf(p.z);float a=9,b=9;for(int k=-1;k<=1;k++)for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){float q=X+i+.15f+.7f*hs(X+i,Y+j,Z+k)-p.x,r=Y+j+.15f+.7f*hs(X+i+91,Y+j,Z+k)-p.y,s=Z+k+.15f+.7f*hs(X+i,Y+j+57,Z+k)-p.z;float d=q*q+r*r+s*s;if(d<a){b=a;a=d;}else if(d<b)b=d;}return sqrtf(b)-sqrtf(a);}
static float blob(V p,V c,V r,float sd){V q=sub(p,c);float s=q.y/r.y;
 float w=1+.05f*sinf(s*2.6f+sd)-.13f*ss(-.60f,-1.0f,s)-.10f*ss(.3f,1.f,s);            // podciety dol
 V e=v(q.x/(r.x*w),q.y/r.y,q.z/(r.z*w));float n=powf(powf(fabsf(e.x),2.7f)+powf(fabsf(e.y),2.7f)+powf(fabsf(e.z),2.7f),1/2.7f);
 float d=(n-1)*fminf(r.x,r.z);
 for(int i=0;i<4;i++){float an=sd+i*1.62f;V nn=norm(v(cosf(an),.18f*sinf(i*2.1f+sd),sinf(an)));d=smax(d,dot(q,nn)-fminf(r.x,r.z)*(.93f+.09f*sinf(i*3+sd)),.55f);}
 return d;}
static float base(V p){float d=smin(blob(p,v(-.55f,4.35f,.3f),v(3.75f,5.5f,3.1f),.7f),blob(p,v(3.1f,2.6f,.9f),v(2.5f,3.4f,2.6f),2.9f),.35f);
 float cut=fabsf(p.x*.93f-p.y*.20f-.95f+.35f*ns(p.y*.7f,3,p.z*.7f))-.045f;d=smax(d,-cut,.12f);  // rysa przez caly glaz
 return d;}
static float map(V p,int o,int far){float d=base(p);
 if(d<1.f){V w=v(p.x+.3f*ns(p.x*.8f,p.y*.8f,p.z*.8f),p.y+.45f*ns(p.x*.45f,p.y*.4f,p.z*.45f),p.z);
  float y=w.y*1.05f;float la=ns(2.3f,y,1.1f)+.5f*ns(5.1f,y*2.3f,2.f);                           // miekkie warstwy
  float big=fbm(v(p.x*.55f,p.y*.7f,p.z*.55f),3);
  d+=-.80f*(big-.45f)-.34f*(ss(.35f,1.15f,la)-.5f);
  float led=ns(p.x*.38f+2,w.y*1.7f,p.z*.38f);d+=.26f*ss(.60f,.80f,led);                              // poziome wciecia
  if(o>2){float mk=ss(.52f,.72f,ns(p.x*.42f+6.3f,p.y*.40f+2.2f,p.z*.42f));float c=vor(v(p.x*3.3f,p.y*4.4f,p.z*3.3f));d+=.060f*mk*(1-ss(0,.26f,c));
   float pk=ns(p.x*2.1f+9,p.y*2.4f,p.z*2.1f);d+=.20f*ss(.74f,.90f,pk);
   d-=.10f*(fbm(v(p.x*3.4f,p.y*3.4f,p.z*3.4f),o)-.5f);
   if(o>4)d-=.022f*(ns(p.x*19,p.y*19,p.z*19)-.5f);}}
 d=fmaxf(d,base(p)-.75f);
 float g=.35f*fbm(v(p.x*.5f,0,p.z*.5f),3)-.30f+.05f*ns(p.x*4,0,p.z*4);d=smin(d,(p.y-g)*.9f,.22f);
 if(far){float b2=blob(p,v(-6.3f,1.2f,5.5f),v(2.6f,1.9f,2.0f),2.2f)-.35f*(fbm(v(p.x*.9f,p.y*1.3f,p.z*.9f),4)-.45f);d=fminf(d,b2);
  float b3=blob(p,v(6.7f,1.0f,7.0f),v(2.4f,1.8f,2.f),4.f)-.35f*(fbm(v(p.x*.9f+4,p.y*1.3f,p.z*.9f),4)-.45f);d=fminf(d,b3);}
 return d;}
static V nrm(V p,float e){float c=map(p,6,1);return norm(v(map(v(p.x+e,p.y,p.z),6,1)-c,map(v(p.x,p.y+e,p.z),6,1)-c,map(v(p.x,p.y,p.z+e),6,1)-c));}
typedef struct{const char*n;V L;float sun,amb,fog,dap,flash,sky;}M;
static M ms[5]={
 {"sila",{-.20f,.25f,-1.f},.80f,.045f,.02f,0,1,.015f},   // noc, czolowka
 {"moc",{-.97f,.36f,-.22f},1.55f,.060f,.20f,.45f,0,.20f},  // niskie swiatlo z boku
 {"symulacje",{-.6f,.8f,-.3f},.30f,.23f,.85f,0,0,.62f},   // mgla
 {"taper",{.80f,.60f,-.35f},1.05f,.12f,.50f,.30f,0,.45f},
 {"forma",{-.72f,.80f,-.40f},1.70f,.11f,.45f,.75f,0,.70f}};   // ostre slonce przez drzewa
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);float*P=malloc((size_t)W*H*6*sizeof(float));
 V ro=v(-.35f,2.15f,-14.6f),ta=v(.12f,5.15f,0);V f=norm(sub(ta,ro)),r=norm(cross(v(0,1,0),f)),u=cross(f,r);float fl=3.15f;
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float px=(x+.5f-W*.5f)/(W*.5f),py=-(y+.5f-H*.5f)/(W*.5f);V rd=norm(add(add(mul(r,px),mul(u,py)),mul(f,fl)));
  float t=8;int hit=0;for(int i=0;i<200;i++){V p=add(ro,mul(rd,t));float d=map(p,t<19?6:3,1);if(d<.0007f*t){hit=1;break;}t+=d*.62f;if(t>34)break;}
  float*o=P+((size_t)y*W+x)*6;o[0]=hit?t:-1;if(hit){V p=add(ro,mul(rd,t));V n=nrm(p,.0011f*t*.6f);o[1]=n.x;o[2]=n.y;o[3]=n.z;float ao=0,s=1;for(int i=1;i<=5;i++){float h=.07f*i*i*.6f;ao+=(h-map(add(p,mul(n,h)),4,0))*s;s*=.72f;}o[4]=cl(1-1.05f*ao,0,1);o[5]=base(p);}}
 for(int m=0;m<5;m++){M*q=&ms[m];V L=norm(q->L);float*im=malloc((size_t)W*H*sizeof(float));
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float px=(x+.5f-W*.5f)/(W*.5f),py=-(y+.5f-H*.5f)/(W*.5f);V rd=norm(add(add(mul(r,px),mul(u,py)),mul(f,fl)));float*o=P+((size_t)y*W+x)*6;
  // las: jasne tlo, pnie w kilku planach
  float col=q->sky*(.75f+.35f*ss(-1.2f,1.4f,py)+.22f*(fbm(v(px*2.2f,py*2.f,4),4)-.5f));
  for(int k=0;k<5;k++){float sc=6.2f-1.05f*k,bx=px*sc+k*13.7f+.10f*sinf(py*1.3f+k*2);float id=floorf(bx);if(hs(id,k,7)<.55f){float cx=id+.5f+.5f*(hs(id,k,1)-.5f)+(py*.10f)*(hs(id,k,3)-.5f);float w=(.045f+.10f*hs(id,k,2)*hs(id,k,5));w*=1+.25f*(ns(bx*3,py*7,k)-.5f);float e=.035f+.05f*(4-k)*.25f;float in=1-ss(w-e,w+e,fabsf(bx-cx));float dp=(float)k/4;float tr=q->sky*mx(.72f,.07f,dp)*(.8f+.4f*ns(bx*9,py*5,k));col=mx(col,tr,in);}}
  {float lf=.62f*fbm(v(px*2.6f+2,py*3.4f,8),4)+.38f*fbm(v(px*21,py*24,3),3);col=mx(col,q->sky*.10f,ss(.43f,.53f,lf+.10f*(py-1.f))*ss(.35f,1.2f,py)*.9f);}  // liscie u gory
  if(o[0]>0){float t=o[0];V p=add(ro,mul(rd,t)),n=v(o[1],o[2],o[3]);float sh=1;
   if(!q->flash){float tt=.05f;for(int i=0;i<44;i++){float d=map(add(p,mul(L,tt)),4,0);sh=fminf(sh,10*d/tt+.02f);tt+=cl(d*.8f,.03f,.6f);if(sh<.01f||tt>9)break;}sh=cl(sh,0,1);}
   int rock=o[5]<.75f&&p.y>.12f;float st=fbm(v(p.x*1.1f,p.y*.45f,p.z*1.1f),4);float str=ns(p.x*5.5f,p.y*.55f,p.z*5.5f);   // zacieki
   float alb=mx(.24f,.60f,ss(.28f,.62f,st));alb=mx(alb,.17f,ss(.60f,.84f,str)*.55f*ss(3.f,7.f,p.y+2*st));alb*=.86f+.28f*ns(p.x*24,p.y*24,p.z*24);
   float lich=ss(.60f,.68f,fbm(v(p.x*2.6f+5,p.y*2.6f,p.z*2.6f),4));alb=mx(alb,.74f,lich*.45f);
   float ch=ss(.66f,.80f,ns(p.x*1.5f+31,p.y*1.6f,p.z*1.5f));alb=mx(alb,.95f,rock&&n.y<.6f?ch*.55f*ss(.35f,.6f,fbm(v(p.x*7,p.y*7,p.z*7),3)):0);  // magnezja
   if(!rock)alb=.10f+.26f*fbm(v(p.x*5,0,p.z*5),4)-.10f*ss(.55f,.7f,ns(p.x*11,1,p.z*11));
   float g=1;if(q->dap>0){V s=sub(p,mul(L,p.y/L.y));float dd=fbm(v(s.x*.85f+m,2,s.z*.85f),4);g=mx(1,ss(.40f,.56f,dd),q->dap);}
   float df=cl(dot(n,L),0,1)*sh*g,li;
   if(q->flash){V l2=norm(sub(add(ro,v(-.5f,.7f,0)),p));float cx=px+.02f,cy=py+.28f;float cone=expf(-(cx*cx*1.0f+cy*cy*.42f));li=q->sun*powf(cl(dot(n,l2),0,1),1.25f)*cone*1.15f+q->amb*(.4f+.6f*n.y)*o[4];li*=mx(.55f,1,o[4]);}
   else li=q->sun*df+q->amb*(1.15f+.75f*n.y)*o[4]*1.5f;
   float cc=alb*li;float fg=(1-expf(-powf(cl((t-11.5f)/11,0,3),1.6f)))*q->fog;cc=mx(cc,q->sky*.9f,cl(fg,0,1));col=cc;}
  im[(size_t)y*W+x]=col;}
 char fn[64];sprintf(fn,"g_%s.f32",q->n);FILE*F=fopen(fn,"wb");fwrite(im,4,(size_t)W*H,F);fclose(F);free(im);}
}
