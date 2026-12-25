// Piekarz światła: 3 kanały (księżyc, niebo, świece) dla próbek (teksele lightmap i wierzchołki). Embree 4.
// użycie: bake scena.bin wynik.bin [promienie_pośrednie] [cam plik.ppm ...]
#include <embree4/rtcore.h>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <thread>
#include <atomic>
#include <algorithm>
#include <chrono>
using namespace std;
struct V{float x,y,z;V(float a=0,float b=0,float c=0):x(a),y(b),z(c){}};
static inline V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}static inline V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V operator*(V a,float s){return V(a.x*s,a.y*s,a.z*s);}static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}static inline float len(V a){return sqrtf(dot(a,a));}static inline V nrm(V a){float l=len(a);return l>0?a*(1/l):V(0,1,0);}
struct Tri{float p[9];unsigned char aN,aT,era,flag;};           // era: 1=teraz 2=wtedy ; flag: 1=dwustronne(ignorowane) 2=szkło(prześwit)
struct Samp{float p[3],n[3];float bias;int era;};                   // era próbki 1/2/3
struct Light{float p[3],r,I;float cone,dx,dy,dz;};                // świece (WTEDY)
struct Beam{float p[3],r,d[3],spread,I;};                         // dodatkowe snopy księżyca (TERAZ): tarcza r w p, kierunek światła d
struct Hdr{int nTri,nSamp,nLight,nBeam;float moon[3],moonSize,moonI,skyTop,skyHor,skyGround,skyThen;int mode;};
static Hdr H;static vector<Tri>T;static vector<Samp>S;static vector<Light>L;static vector<Beam>B;static vector<float>Out;
static RTCDevice dev;static RTCScene scn[2];static vector<int>mapT[2];
struct Rng{unsigned long long s;Rng(unsigned long long k):s(k*0x9E3779B97F4A7C15ull+0x1234567){next();next();}inline unsigned next(){s^=s<<13;s^=s>>7;s^=s<<17;return (unsigned)(s>>32);}inline float f(){return (next()>>8)*(1.f/16777216.f);}};
static void onb(V n,V&t,V&b){float s=n.z>=0?1.f:-1.f,a=-1/(s+n.z),c=n.x*n.y*a;t=V(1+s*n.x*n.x*a,s*c,-s*n.x);b=V(c,s+n.y*n.y*a,-n.y);}
static V cosDir(V n,float u,float v){float r=sqrtf(u),p=6.2831853f*v;V t,b;onb(n,t,b);return nrm(t*(r*cosf(p))+b*(r*sinf(p))+n*sqrtf(max(0.f,1-u)));}
static inline bool hit(int e,V o,V d,float tn,float tf,int&id,float&t,V&ng){RTCRayHit r;r.ray.org_x=o.x;r.ray.org_y=o.y;r.ray.org_z=o.z;r.ray.dir_x=d.x;r.ray.dir_y=d.y;r.ray.dir_z=d.z;r.ray.tnear=tn;r.ray.tfar=tf;r.ray.mask=-1;r.ray.flags=0;r.ray.time=0;r.hit.geomID=RTC_INVALID_GEOMETRY_ID;r.hit.instID[0]=RTC_INVALID_GEOMETRY_ID;rtcIntersect1(scn[e],&r);if(r.hit.geomID==RTC_INVALID_GEOMETRY_ID)return false;id=mapT[e][r.hit.primID];t=r.ray.tfar;ng=nrm(V(r.hit.Ng_x,r.hit.Ng_y,r.hit.Ng_z));return true;}
static inline bool occ(int e,V o,V d,float tn,float tf){RTCRay r;r.org_x=o.x;r.org_y=o.y;r.org_z=o.z;r.dir_x=d.x;r.dir_y=d.y;r.dir_z=d.z;r.tnear=tn;r.tfar=tf;r.mask=-1;r.flags=0;r.time=0;rtcOccluded1(scn[e],&r);return r.tfar<0;}
static float sky(V d){float y=d.y;if(y<0)return H.skyGround;return H.skyHor+(H.skyTop-H.skyHor)*powf(y,.5f);}
static float moonAt(V p,V n,Rng&g){V m(H.moon[0],H.moon[1],H.moon[2]);float c=dot(n,m);float s=0;if(c>0){V t,b;onb(m,t,b);float r=H.moonSize*sqrtf(g.f()),a=6.2831853f*g.f();V d=nrm(m+t*(r*cosf(a))+b*(r*sinf(a)));if(!occ(0,p,d,.004f,1e4f))s+=c*H.moonI;}
  for(auto&b:B){V bd(b.d[0],b.d[1],b.d[2]);float cc=-dot(n,bd);if(cc<=0)continue;V bp(b.p[0],b.p[1],b.p[2]);// cofnij punkt na tarczę
    V t,q;onb(bd,t,q);float rr=b.spread*sqrtf(g.f()),a=6.2831853f*g.f();V d=nrm(bd*-1.f+t*(rr*cosf(a))+q*(rr*sinf(a)));float den=dot(d,bd);if(den>=0)continue;float k=dot(bp-p,bd)/den;if(k<=0)continue;V h=p+d*k;float dd=len(h-bp);if(dd>b.r)continue;if(!occ(0,p,d,.004f,k-.01f))s+=cc*b.I;}
  return s;}
static inline float litR(const Light&l,V p,V n){V d(l.p[0]-p.x,l.p[1]-p.y,l.p[2]-p.z);float d2=dot(d,d),c=dot(n,d);if(c<=0)return 0;float il=1/sqrtf(d2);return l.I*c*il/(d2+.02f);}
static float candleAll(V p,V n,Rng&g,int per){float s=0;for(auto&l:L){float e=litR(l,p,n);if(e<2e-5f)continue;int k=e<.004f?1:per;float v=0;for(int i=0;i<k;i++){V q(l.p[0]+(g.f()-.5f)*2*l.r,l.p[1]+(g.f()-.5f)*2*l.r,l.p[2]+(g.f()-.5f)*2*l.r);V d=q-p;float t=len(d);if(!occ(1,p,d*(1/t),.004f,t-.03f))v+=1;}s+=e*v/k;}return s;}
static float candleOne(V p,V n,Rng&g){if(L.empty())return 0;const int M=min<int>(14,L.size());float ws=0,pick=0;int id=-1;for(int i=0;i<M;i++){int k=M==(int)L.size()?i:min<int>(L.size()-1,g.f()*L.size());float w=litR(L[k],p,n);ws+=w;if(w>0&&g.f()*ws<w){id=k;pick=w;}}if(id<0)return 0;float W=ws*L.size()/M;(void)pick;auto&l=L[id];V q(l.p[0]+(g.f()-.5f)*2*l.r,l.p[1]+(g.f()-.5f)*2*l.r,l.p[2]+(g.f()-.5f)*2*l.r);V d=q-p;float t=len(d);return occ(1,p,d*(1/t),.004f,t-.03f)?0:W;}
// ścieżka: zwraca (księżyc, niebo) lub (świece, niebo_wtedy)
static void path(int e,V o,V d,Rng&g,float&A,float&K){float th=1;A=K=0;for(int b=0;b<5;b++){int id;float t;V ng;if(!hit(e,o,d,.002f,1e4f,id,t,ng)){K+=th*(e==0?sky(d):sky(d)*H.skyThen);return;}const Tri&q=T[id];if(q.flag&2){o=o+d*(t+.003f);b--;th*=.92f;if(th<.02f)return;continue;}
    if(dot(ng,d)>0){if(!(q.flag&1)&&b==0&&t<.02f){A=K=0;return;}ng=ng*-1.f;}float al=(e==0?q.aN:q.aT)/255.f;V p=o+d*t+ng*.003f;th*=al;if(th<.01f)return;A+=th*(e==0?moonAt(p,ng,g):candleOne(p,ng,g));if(b>=2){float c=min(.95f,th*2);if(g.f()>c)return;th/=c;}d=cosDir(ng,g.f(),g.f());o=p;}}
static void one(size_t i,int N,int ND){Samp&s=S[i];V n(s.n[0],s.n[1],s.n[2]),p(s.p[0]+n.x*s.bias,s.p[1]+n.y*s.bias,s.p[2]+n.z*s.bias);Rng g(i+1);float*o=&Out[i*6];int m=(int)floorf(sqrtf((float)N));
  if(s.era&1){float a=0;for(int k=0;k<ND;k++)a+=moonAt(p,n,g);o[0]=a/ND;float A=0,K=0;for(int y=0;y<m;y++)for(int x=0;x<m;x++){V d=cosDir(n,(x+g.f())/m,(y+g.f())/m);float c,k;path(0,p,d,g,c,k);A+=min(c,6.f);K+=k;}o[1]=A/(m*m);o[2]=K/(m*m);}
  if(s.era&2){o[3]=candleAll(p,n,g,ND>24?5:3);float A=0,K=0;for(int y=0;y<m;y++)for(int x=0;x<m;x++){V d=cosDir(n,(x+g.f())/m,(y+g.f())/m);float c,k;path(1,p,d,g,c,k);A+=min(c,4.f);K+=k;}o[4]=A/(m*m);o[5]=K/(m*m);}}
int main(int c,char**v){FILE*f=fopen(v[1],"rb");if(!f)return 1;if(fread(&H,sizeof H,1,f)!=1)return 2;T.resize(H.nTri);S.resize(H.nSamp);L.resize(H.nLight);B.resize(H.nBeam);size_t r=0;r+=fread(T.data(),sizeof(Tri),H.nTri,f);r+=fread(L.data(),sizeof(Light),H.nLight,f);r+=fread(B.data(),sizeof(Beam),H.nBeam,f);r+=fread(S.data(),sizeof(Samp),H.nSamp,f);fclose(f);
  auto t0=chrono::steady_clock::now();int N=c>3?atoi(v[3]):64,ND=c>4?atoi(v[4]):16,nt=c>5?atoi(v[5]):thread::hardware_concurrency();dev=rtcNewDevice(nullptr);
  for(int e=0;e<2;e++){scn[e]=rtcNewScene(dev);vector<int>&m=mapT[e];for(int i=0;i<H.nTri;i++)if(T[i].era&(1<<e))m.push_back(i);RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_TRIANGLE);float*vb=(float*)rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,12,max<size_t>(1,m.size())*3);unsigned*ib=(unsigned*)rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,12,max<size_t>(1,m.size()));for(size_t i=0;i<m.size();i++){memcpy(vb+i*9,T[m[i]].p,36);ib[i*3]=i*3;ib[i*3+1]=i*3+1;ib[i*3+2]=i*3+2;}rtcCommitGeometry(g);rtcAttachGeometry(scn[e],g);rtcReleaseGeometry(g);rtcCommitScene(scn[e]);}
  Out.assign((size_t)H.nSamp*6,0);atomic<size_t>q{0};vector<thread>P;for(int i=0;i<nt;i++)P.emplace_back([&]{for(;;){size_t a=q.fetch_add(512);if(a>=S.size())break;for(size_t k=a;k<min(S.size(),a+512);k++)one(k,N,ND);}});for(auto&t:P)t.join();
  f=fopen(v[2],"wb");fwrite(Out.data(),4,Out.size(),f);fclose(f);double s=chrono::duration<double>(chrono::steady_clock::now()-t0).count();fprintf(stderr,"bake: %d tri, %d probek, %d swiec, %.1fs (%.2f Mprobek/min)\n",H.nTri,H.nSamp,H.nLight,s,H.nSamp/s*60/1e6);}
