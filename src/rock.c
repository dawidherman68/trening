// render wapiennej turni: geometria raz, światło w 5 porach dnia
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <omp.h>
typedef struct{float x,y,z;}V;
static inline V v(float x,float y,float z){return(V){x,y,z};}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V norm(V a){return mul(a,1/sqrtf(dot(a,a)+1e-12f));}
static inline V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline V mix3(V a,V b,float t){return add(mul(a,1-t),mul(b,t));}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float ss(float a,float b,float x){float t=cl((x-a)/(b-a),0,1);return t*t*(3-2*t);}
static inline float hs(int x,int y,int z){unsigned h=x*374761393u+y*668265263u+z*2147483647u*3u+z*1274126177u;h=(h^(h>>13))*1274126177u;h^=h>>16;return(h&0xffffff)/16777215.f;}
static float ns(float x,float y,float z){float fx=floorf(x),fy=floorf(y),fz=floorf(z);int X=fx,Y=fy,Z=fz;x-=fx;y-=fy;z-=fz;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);
 float a=hs(X,Y,Z),b=hs(X+1,Y,Z),c=hs(X,Y+1,Z),d=hs(X+1,Y+1,Z),e=hs(X,Y,Z+1),f=hs(X+1,Y,Z+1),g=hs(X,Y+1,Z+1),h=hs(X+1,Y+1,Z+1);
 float p=a+(b-a)*x,q=c+(d-c)*x,r=e+(f-e)*x,s=g+(h-g)*x;p+=(q-p)*y;r+=(s-r)*y;return p+(r-p)*z;}
static float fbm(V p,int o){float a=.5f,s=0;for(int i=0;i<o;i++){s+=a*ns(p.x,p.y,p.z);p=v(p.x*2.03f+7.1f,p.y*2.01f+3.3f,p.z*2.02f+1.7f);a*=.5f;}return s;}
static float ridg(V p,int o){float a=.5f,s=0;for(int i=0;i<o;i++){float n=1-fabsf(2*ns(p.x,p.y,p.z)-1);s+=a*n*n;p=v(p.x*2.1f+4.1f,p.y*2.05f+1.3f,p.z*2.07f+9.7f);a*=.5f;}return s;}
static float smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h);}
static float smax(float a,float b,float k){return -smin(-a,-b,k);}
// ścięta turnia: zaokrąglony wielościan, zwężany ku górze
static float tower(V p,float cx,float cz,float h,float r,float lean,float seed){
 V q=v(p.x-cx-lean*p.y,p.y,p.z-cz);
 float t=cl(q.y/h,0,1.2f);float R=r*(1.12f-.42f*t+.16f*sinf(t*7+seed)+.08f*sinf(t*17+seed*2));
 float a1=seed,d=-1e9f;for(int i=0;i<6;i++){float an=a1+i*1.0472f+.35f*sinf(i*2.3f+seed);float e=q.x*cosf(an)+q.z*sinf(an)-R*(.86f+.16f*sinf(i*1.7f+seed*3));d=smax(d,e,.12f);}
 d=smax(d,q.y-h+.9f*(ns(q.x*1.1f+seed,2,q.z*1.1f)-.2f),.25f);return d*.92f;}
static float base(V p){float d=tower(p,.75f,0,13.2f,2.35f,.015f,1.3f);
 d=smin(d,tower(p,3.35f,.9f,8.1f,1.7f,.04f,4.1f),.3f);d=smin(d,tower(p,-1.9f,1.5f,5.9f,1.3f,-.03f,2.7f),.3f);return d;}
static float map(V p,int o){float d=base(p),b0=d;
 float g=.9f*(fbm(v(p.x*.35f,0,p.z*.35f),4))-.55f-.12f*(p.z+3);float gr=(p.y-g)*.8f; // stok
 if(d<1.2f){V w=v(p.x+.35f*ns(p.x*.9f,p.y*.5f,p.z*.9f),p.y,p.z+.35f*ns(p.x*.9f+9,p.y*.5f,p.z*.9f));
  float cr=ridg(v(w.x*.95f,w.y*.34f,w.z*.95f),o>4?4:o);          // pionowe rysy i filary
  float st=ns(1.3f,w.y*1.9f+.8f*ns(w.x*.5f,w.y*.3f,w.z*.5f),4);     // warstwy
  float fi=fbm(v(w.x*3.1f,w.y*2.2f,w.z*3.1f),o);
  float pk=ss(.62f,.8f,ns(w.x*1.6f,w.y*1.5f,w.z*1.6f));             // dziury i nyże
  float q1=w.x*.95f+.45f*w.z+.9f*ns(w.x*.6f,w.y*.45f,w.z*.6f)+.22f*ns(w.x*2.6f,w.y*2.2f,w.z*2.6f),q2=w.y*1.15f+.5f*ns(w.x*.7f,w.y*.3f,w.z*.7f)+.16f*ns(w.x*3,w.y*2,w.z*3);
  float j1=fabsf(q1-floorf(q1)-.5f),j2=fabsf(q2-floorf(q2)-.5f),mk=ss(.42f,.62f,ns(w.x*.8f+5,w.y*.7f,w.z*.8f));  // spękania: pion i warstwy
  float bl=1-mk*.85f*(1-ss(0,.05f,j1))-.55f*(1-ss(0,.045f,j2));float blk=hs((int)floorf(q1+.5f),(int)floorf(q2+.5f),3)-.5f;
  d+=-.50f*(cr-.35f)-.30f*(ss(.3f,.7f,st)-.5f)-.24f*(fi-.5f)+.22f*pk+.085f*(1-cl(bl,0,1))+.10f*blk*ss(0,.08f,fminf(j1,j2));}
 d=fmaxf(d,b0-(p.y>12.6f?.10f:.34f)); return smin(d,gr,.25f);}
static V nrm(V p,float e){float c=map(p,6);return norm(v(map(v(p.x+e,p.y,p.z),6)-c,map(v(p.x,p.y+e,p.z),6)-c,map(v(p.x,p.y,p.z+e),6)-c));}
typedef struct{const char*n;V sun,sc,zen,hor,amb,fog;float stars,disk,sint;}M;
static M ms[5]={
 {"sila",{-.75f,.62f,-.55f},{.50f,.66f,1.05f},{.020f,.034f,.095f},{.105f,.175f,.34f},{.050f,.080f,.165f},{.085f,.145f,.29f},1,0,.95f},
 {"moc",{-.9f,.20f,-.35f},{.95f,.48f,.62f},{.055f,.065f,.20f},{.62f,.30f,.42f},{.095f,.095f,.20f},{.40f,.235f,.36f},.45f,0,1.15f},
 {"symulacje",{-.85f,.28f,-.42f},{1.45f,.70f,.42f},{.13f,.19f,.42f},{1.05f,.52f,.36f},{.17f,.165f,.27f},{.80f,.46f,.40f},.0f,0,1.25f},
 {"taper",{-.75f,.42f,-.55f},{1.6f,1.05f,.60f},{.22f,.40f,.70f},{1.08f,.78f,.52f},{.24f,.27f,.36f},{.90f,.72f,.56f},0,0,1.2f},
 {"forma",{-.62f,.68f,-.62f},{1.65f,1.36f,1.0f},{.15f,.40f,.80f},{.72f,.86f,.96f},{.30f,.38f,.50f},{.70f,.82f,.92f},0,0,1.2f}};
int main(int c,char**a){int W=atoi(a[1]),H=atoi(a[2]);float*P=malloc(W*H*4*sizeof(float)*2);
 V ro=v(-.5f,2.0f,-14.2f),ta=v(.72f,5.75f,0);V f=norm(sub(ta,ro)),r=norm(cross(v(0,1,0),f)),u=cross(f,r);float fl=2.05f;
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float px=(x+.5f-W*.5f)/(W*.5f),py=-(y+.5f-H*.5f)/(W*.5f);V rd=norm(add(add(mul(r,px),mul(u,py)),mul(f,fl)));
  float t=6;int hit=0;for(int i=0;i<230;i++){V p=add(ro,mul(rd,t));float d=map(p,t<30?6:3);if(d<.0009f*t){hit=1;break;}t+=d*.52f;if(t>38)break;}
  float*o=P+(y*W+x)*8;o[0]=hit?t:-1;if(hit){V p=add(ro,mul(rd,t));V n=nrm(p,.0016f*t*.6f);o[1]=n.x;o[2]=n.y;o[3]=n.z;float ao=0,s=1;for(int i=1;i<=5;i++){float h=.09f*i*i*.55f;ao+=(h-map(add(p,mul(n,h)),4))*s;s*=.72f;}o[4]=cl(1-1.15f*ao,0,1);o[5]=fbm(v(p.x*1.3f,p.y*.5f,p.z*1.3f),4);o[6]=ns(p.x*7,p.y*1.1f,p.z*7);o[7]=base(p);}}
 for(int m=0;m<5;m++){M*q=&ms[m];V L=norm(q->sun);unsigned char*im=malloc(W*H*3);
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float px=(x+.5f-W*.5f)/(W*.5f),py=-(y+.5f-H*.5f)/(W*.5f);V rd=norm(add(add(mul(r,px),mul(u,py)),mul(f,fl)));float*o=P+(y*W+x)*8;V col;
  float el=cl(rd.y*1.55f+.16f,0,1);V sky=mix3(q->hor,q->zen,powf(el,.55f));
  // poświata od strony słońca
  float gl=powf(cl(1-sqrtf((px+1.1f)*(px+1.1f)*.5f+(py+.15f)*(py+.15f)*.8f)/1.7f,0,1),2);sky=add(sky,mul(q->sc,gl*.32f));
  float cu=fbm(v(px*1.6f+3,py*5.2f+m*3,2.2f),5);sky=mix3(sky,add(q->hor,mul(q->sc,.18f)),ss(.5f,.78f,cu)*.42f*ss(-.2f,.5f,py));
  if(q->stars>0){int X=x*1170/W,Y=y*1170/W;float h=hs(X,Y,5);if(h>.99915f)sky=add(sky,mul(v(.75f,.85f,1),q->stars*ss(.0f,.5f,el)*(hs(X,Y,9)*.9f+.15f)));}
  // dalekie grzbiety
  for(int k=0;k<4;k++){float h=-.62f-.02f*k+.18f*(3-k)*.35f+(.20f-.02f*k)*(ridg(v(px*(1.1f+.5f*k)+k*7.7f,1.1f*k,3),4)-.4f);if(py<h-.12f*k){float d=(float)k/3;V b=mix3(q->fog,mul(q->amb,.95f),.22f+.62f*d);sky=mix3(b,q->fog,cl((h-.12f*k-py)*1.5f,0,1)*.55f);}}
  col=sky;
  if(o[0]>0){float t=o[0];V p=add(ro,mul(rd,t)),n=v(o[1],o[2],o[3]);float sh=1,tt=.05f;for(int i=0;i<44;i++){float d=map(add(p,mul(L,tt)),4);sh=fminf(sh,9*d/tt+.02f);tt+=cl(d*.8f,.03f,.6f);if(sh<.01f||tt>9)break;}sh=cl(sh,0,1);
   float rock=1-ss(.05f,.45f,o[7]);V alb=mix3(v(.27f,.262f,.255f),v(.52f,.485f,.43f),ss(.28f,.62f,o[5]));alb=mix3(alb,v(.27f,.25f,.245f),ss(.6f,.85f,o[6])*.5f);alb=mix3(alb,v(.62f,.43f,.28f),ss(.52f,.7f,o[5])*.35f);
   float up=ss(.55f,.8f,n.y);V gr=mix3(v(.085f,.12f,.07f),v(.16f,.19f,.09f),o[5]);alb=mix3(alb,gr,rock>.5f?up*.75f:1);
   float df=cl(dot(n,L),0,1)*sh;float sk=.55f+.45f*n.y;float bo=cl(-n.x*.2f-n.y*.5f+.3f,0,1);
   V li=add(mul(q->sc,df*1.95f*q->sint),mul(q->amb,(sk*2.5f)*o[4]));li=add(li,mul(q->sc,bo*.11f*o[4]));
   float rim=powf(cl(1+dot(n,rd),0,1),3)*cl(-n.x+.2f,0,1);li=add(li,mul(q->sc,rim*.5f*sh));
   col=v(alb.x*li.x,alb.y*li.y,alb.z*li.z);
   float fg=1-expf(-powf(cl((t-9)/24,0,3),1.5f));fg=cl(fg+.75f*ss(1.6f,-1.6f,p.y),0,1);col=mix3(col,q->fog,fg);}
  // las na pierwszym planie
  for(int L2=0;L2<3;L2++){float sc=(5.5f-1.35f*L2),bx=px*sc+L2*17.3f;float top=-9;for(int j=-2;j<=2;j++){float id=floorf(bx)+j;float cx=id+.5f+.55f*(hs(id,L2,1)-.5f)*1.3f;float hh=(.24f+.30f*hs(id,L2,2))*(L2==0?.62f:L2==1?.85f:1.1f);float gy=-1.27f-.085f*L2+.05f*sinf(px*2.1f+L2*2)+.02f*L2;float dx=fabsf(bx-cx)/sc;float yy=(py-gy)/hh;if(yy>-3&&yy<1){float w=(1-yy)*hh*.24f;float jag=.62f+.38f*fabsf(sinf(yy*21+id*3+dx*30))+.25f*(ns(bx*22,py*60,id)-.5f);if(yy<0){w=hh*.035f;jag=1;}if(dx<w*jag)top=1;}if(py<gy-.02f)top=1;}
   if(top>0){float k2=L2==0?.55f:L2==1?.26f:.06f;V tc=mix3(mul(q->amb,.16f),q->fog,k2);col=mix3(tc,col,0);}}
  // filmowe odwzorowanie tonów
  float*k=(float*)&col;for(int i=0;i<3;i++){float X=k[i]*1.08f;X=(X*(2.51f*X+.03f))/(X*(2.43f*X+.59f)+.14f);X=powf(cl(X,0,1),1/2.2f);X+=(hs(x,y,i+m*7)-.5f)*.012f;im[(y*W+x)*3+i]=cl(X,0,1)*255;}}
 char fn[64];sprintf(fn,"r_%s.ppm",q->n);FILE*F=fopen(fn,"wb");fprintf(F,"P6\n%d %d\n255\n",W,H);fwrite(im,1,W*H*3,F);fclose(F);free(im);}
}
