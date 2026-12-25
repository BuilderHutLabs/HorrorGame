// Panorama nocnego nieba: Droga Mleczna z pyłem, ziarno gwiazd, poświata księżyca. g++ -O3 -march=native -fopenmp sky.cpp -o sky; ./sky out.raw W H
#include <cstdio>
#include <cmath>
#include <vector>
#include <random>
#include <cstdlib>
#include <algorithm>
using namespace std;typedef float F;struct V{F x,y,z;};
static V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};}static V operator*(V a,F k){return{a.x*k,a.y*k,a.z*k};}static F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}static V nz(V a){return a*(1/sqrtf(dot(a,a)));}
static inline unsigned hs(int x,int y,int z){unsigned h=(unsigned)x*374761393u+(unsigned)y*668265263u+(unsigned)z*2147483647u;h=(h^(h>>13))*1274126177u;return h^(h>>16);}
static inline F gr(int ix,int iy,int iz,F x,F y,F z){static const F G[12][3]={{1,1,0},{-1,1,0},{1,-1,0},{-1,-1,0},{1,0,1},{-1,0,1},{1,0,-1},{-1,0,-1},{0,1,1},{0,-1,1},{0,1,-1},{0,-1,-1}};const F*g=G[hs(ix,iy,iz)%12];return g[0]*x+g[1]*y+g[2]*z;}
static F pn(V p){int i=floorf(p.x),j=floorf(p.y),k=floorf(p.z);F x=p.x-i,y=p.y-j,z=p.z-k;auto f=[](F t){return t*t*t*(t*(t*6-15)+10);};F u=f(x),v=f(y),w=f(z);auto L=[](F a,F b,F t){return a+(b-a)*t;};
 return L(L(L(gr(i,j,k,x,y,z),gr(i+1,j,k,x-1,y,z),u),L(gr(i,j+1,k,x,y-1,z),gr(i+1,j+1,k,x-1,y-1,z),u),v),L(L(gr(i,j,k+1,x,y,z-1),gr(i+1,j,k+1,x-1,y,z-1),u),L(gr(i,j+1,k+1,x,y-1,z-1),gr(i+1,j+1,k+1,x-1,y-1,z-1),u),v),w);}
static F fbm(V p,int o,F g=.52){F s=0,a=.5;for(int i=0;i<o;i++){s+=a*pn(p);p={(.8f*p.y+.6f*p.z)*2.03f+3.1f,(-.8f*p.x+.36f*p.y-.48f*p.z)*2.03f+7.7f,(-.6f*p.x-.48f*p.y+.64f*p.z)*2.03f+1.3f};a*=g;}return s*.95f+.5f;}
static F ridge(V p,int o){F s=0,a=.5,n=0;for(int i=0;i<o;i++){s+=a*(1-fabsf(pn(p))*1.9f);n+=a;p={(.8f*p.y+.6f*p.z)*2.1f+3.1f,(-.8f*p.x+.36f*p.y-.48f*p.z)*2.1f+7.7f,(-.6f*p.x-.48f*p.y+.64f*p.z)*2.1f+1.3f};a*=.5f;}return s/n;}
static F ss(F a,F b,F x){x=min(1.f,max(0.f,(x-a)/(b-a)));return x*x*(3-2*x);}static F mix(F a,F b,F k){return a+(b-a)*k;}static V mx(V a,V b,F k){return a+(b+a*-1)*k;}
static V dir(F az,F el){return{cosf(el)*sinf(az),sinf(el),-cosf(el)*cosf(az)};}
const F D=3.14159265f/180;
int main(int c,char**v){int W=atoi(v[2]),H=atoi(v[3]);const V A=dir(27*D,6*D),B=dir(-19*D,54*D),N=nz(cross(A,B)),M=nz({-.52,.74,.42}),C=dir(2*D,33*D);vector<V>I(W*H);vector<F>Br(W*H);
#pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F el=((H-1-y+.5f)/H*92-2)*D,az=((x+.5f)/W-.5f)*360*D;V d=dir(az,el);
  // kształt obłoków liczony w dwóch punktach: różnica daje światło i cień na kłębach
  struct R{F b,env,dust;V w;};auto shape=[&](V d,bool full)->R{V w={fbm(d*1.9f+V{3,1,7},5)-.5f,fbm(d*1.9f+V{11,5,2},5)-.5f,fbm(d*1.9f+V{23,8,4},5)-.5f};V q=d+w*.55f;F lat=dot(d,N)+w.x*.34f+w.y*.10f,core=ss(-.1f,1.f,dot(d,C));
  F wid=.18f+.17f*core,env=expf(-lat*lat/(wid*wid)),mid=expf(-(lat-.02f)*(lat-.02f)/(.075f*.075f));
  F puff=fbm(q*3.1f+V{1,9,3},8,.54f),bil=ridge(q*5.2f+V{5,2,8},6),fine=full?fbm(d*15.f+w*3.f,6,.6f):.5f;
  F dens=env*(.24f+.98f*puff+.42f*(bil-.5f));F cloud=ss(.16f,1.02f,dens);
  F ds=fbm(q*2.35f+V{40,3,9},8,.56f)+.16f*mid+.12f*(ridge(q*7.f+V{2,2,2},5)-.5f);F dust=ss(.510f,.680f,ds);F dust2=ss(.48f,.70f,fbm(q*5.2f+V{7,30,1},7,.56f)+.06f*mid);
  F b=cloud*(1-.86f*dust)*(1-.55f*dust2)*(.50f+1.0f*fine)*(.42f+.86f*core);return{max(0.f,b),env,dust,w};};
  R r0=shape(d,true);const V LD=nz(cross(cross(d,nz(V{-.55f,.80f,-.10f})),d));R r1=shape(nz(d+LD*.022f),false),r2=shape(d,false);V w=r0.w;F env=r0.env,dust=r0.dust;F shd=min(1.75f,max(.38f,1.f+(r2.b-r1.b)*5.2f));F b=r0.b*1.75f*shd;b=b/(1.f+.42f*b);
  F core0=ss(-.1f,1.f,dot(d,C));F up=max(0.f,sinf(el));V bg=mx({.0235f,.0320f,.0470f},{.0062f,.0085f,.0140f},powf(up,.55f));
  V co=mx(V{.046f,.072f,.122f},V{.135f,.168f,.222f},ss(.08f,.60f,b));co=mx(co,V{.30f,.265f,.240f},ss(.48f,1.05f,b)*(.30f+.70f*ss(.47f,.64f,fbm(d*3.3f+V{9,9,9},4))));
  F red=ss(.60f,.72f,fbm(d*6.5f+V{60,1,1},5))*env*.5f*(1-dust);V s=bg*(1-.35f*dust*env)+co*b*.96f+V{.030f,.047f,.079f}*(env*(.40f+.75f*core0)*(1-.55f*dust))+V{.040f,.012f,.016f}*red*ss(.02f,.3f,r0.b);
  F mm=max(0.f,dot(d,M)),gl=powf(mm,10.f);s=s+V{.050f,.066f,.092f}*(gl*.55f+powf(mm,60.f)*1.1f+powf(mm,3.f)*.10f);
  // cienkie chmury oświetlone księżycem (tylko po stronie księżyca i nisko)
  F cu=1/(up+.16f);V cp={d.x*cu*1.25f,2.f,d.z*cu*1.25f};F cl=fbm(cp+V{w.x,0,w.z}*.8f,7),cs=fbm(cp+V{M.x*.10f,0,M.z*.10f}+V{w.x,0,w.z}*.8f,7);F side=ss(-.25f,.75f,dot(nz(V{d.x,0,d.z}),nz(V{M.x,0,M.z})));F ck=ss(.50f,.72f,cl)*side*ss(.0f,.22f,up)*.85f;F li=min(1.6f,max(0.f,.55f+(cl-cs)*7.f));s=s*(1-.62f*ck)+V{.074f,.092f,.122f}*(ck*li*(.35f+1.5f*powf(mm,4.f)));
  I[y*W+x]=s;Br[y*W+x]=r0.b*1.2f*(1-ck)*(1-gl*.8f)+.018f*(1-ck)*(1-gl);}
 // gwiazdy: gęste ziarno w obłokach, rzadsze poza nimi
 mt19937 r(19);uniform_real_distribution<F>u(0,1);long n=0;for(long k=0;k<9000000;k++){F sy=u(r)*1.03f-.03f;if(sy<0)continue;F el=asinf(min(1.f,sy)),az=(u(r)-.5f)*360*D;int x=min(W-1,(int)((az/D/360+.5f)*W)),y=H-1-(int)((el/D+2)/92*H);if(y<0||y>=H)continue;F b=Br[y*W+x];if(u(r)>.0040f+b*.21f)continue;n++;F m=powf(u(r),-0.62f);F a=.0175f*min(m,16.f)*(1.f+.3f*min(1.f,b*1.6f));
  F ce=max(.05f,cosf(el)),sg=.50f+.10f*min(3.f,m*.12f),sx=sg/ce;F fx=(az/D/360+.5f)*W-.5f,fy=H-1-((el/D+2)/92*H-.5f);int X=min(60,(int)ceilf(sx*2.6f));F t=u(r);V co=t<.55f?V{.84f,.92f,1.10f}:t<.85f?V{1.f,.97f,.92f}:V{1.14f,.90f,.72f};a*=ss(.0f,.10f,sinf(el));
  for(int j=-2;j<=2;j++)for(int i=-X;i<=X;i++){int px=((int)roundf(fx)+i+W)%W,py=(int)roundf(fy)+j;if(py<0||py>=H)continue;F dx=(roundf(fx)+i-fx)/sx,dy=(roundf(fy)+j-fy)/sg;F g=expf(-.5f*(dx*dx+dy*dy));if(g>.02f)I[py*W+px]=I[py*W+px]+co*(a*g);}}
 fprintf(stderr,"gwiazd %ld\n",n);FILE*f=fopen(v[1],"wb");fwrite(I.data(),12,W*H,f);fclose(f);}
