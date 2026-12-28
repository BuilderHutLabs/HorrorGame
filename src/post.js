// Postprodukcja: HDR, poświata, ton filmowy, ziarno, winieta, strach
import * as THREE from 'three';
const val=v=>({value:v}),VS='out vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}';
const T=new THREE.PlaneGeometry(2,2),cam=new THREE.Camera(),sc=new THREE.Scene(),qd=new THREE.Mesh(T);qd.frustumCulled=false;sc.add(qd);
const mat=(f,u)=>new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,vertexShader:VS,fragmentShader:'precision highp float;in vec2 vU;out vec4 o;'+f,uniforms:u,depthTest:false,depthWrite:false});
export const P={exp:val(1),toe:val(.35),sat:val(1),fear:val(0),shock:val(0),fade:val(1),white:val(0),bloom:val(.09),t:val(0),tint:val(new THREE.Vector3(1,1,1)),warm:val(0),vig:val(1),drain:val(0)};
// jeden zepsuty piksel nie może rozlać się w czarną plamę
const CZ='vec3 cz(vec3 c){return mix(clamp(c,0.,60.),vec3(0.),equal(floatBitsToUint(c)&0x7f800000u,uvec3(0x7f800000u)));}';
export class Post{
 constructor(r,ms){this.r=r;this.ms=ms;this.n=6;this.dn=mat(CZ+`uniform sampler2D t;uniform vec2 px;uniform float th;vec3 g(vec2 u){return cz(texture(t,u).rgb);}void main(){vec3 a=g(vU)*4.;vec2 d=px*1.;vec3 s=a+g(vU+d*vec2(-1,-1))+g(vU+d*vec2(1,-1))+g(vU+d*vec2(-1,1))+g(vU+d*vec2(1,1));s/=8.;if(th>0.){float l=max(s.r,max(s.g,s.b));s*=min(1.,8./max(l,1e-4));}o=vec4(s,1.);}`,{t:val(null),px:val(new THREE.Vector2()),th:val(0)});
  this.up=mat(`uniform sampler2D t;uniform vec2 px;uniform float k;void main(){vec2 d=px;vec3 s=texture(t,vU+vec2(-2.*d.x,0)).rgb+texture(t,vU+vec2(2.*d.x,0)).rgb+texture(t,vU+vec2(0,2.*d.y)).rgb+texture(t,vU+vec2(0,-2.*d.y)).rgb+2.*(texture(t,vU+vec2(-d.x,d.y)).rgb+texture(t,vU+d).rgb+texture(t,vU+vec2(d.x,-d.y)).rgb+texture(t,vU-d).rgb);o=vec4(s/12.*k,1.);}`,{t:val(null),px:val(new THREE.Vector2()),k:val(1)});this.up.blending=THREE.AdditiveBlending;this.up.transparent=true;
  this.fin=mat(CZ+`uniform sampler2D t,b;uniform vec2 px;uniform float toe,exp,sat,fear,shock,fade,white,bloom,time,warm,vig,drain;uniform vec3 tint;
   float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
   vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
   void main(){vec2 c=vU-.5;float asp=px.y/px.x;vec2 q=c;float r2=dot(c,c);vec2 u=vU;u+=c*r2*(fear*.10+shock*.35)*sin(time*9.)*.35;float ca=(.0012+fear*.006+shock*.02)*(.3+r2*3.);
    vec3 a;a.r=texture(t,u+c*ca).r;a.g=texture(t,u).g;a.b=texture(t,u-c*ca).b;a=cz(a);vec3 g=cz(texture(b,u).rgb);a=mix(a,g,bloom*(1.+fear*.5));a*=exp;
    float l=dot(a,vec3(.25,.65,.1));a=max(mix(vec3(l),a,sat*(1.-drain*.85)),0.);a=mix(a,vec3(l)*vec3(1.08,1.,.84),smoothstep(.35,5.,l)*.50);a*=tint;a+=vec3(.03,.0,.0)*shock;
    a=mix(aces(a*.92),1.-exp2(-a*1.51),toe);a=pow(a,vec3(1./2.2));
    float v=smoothstep(1.05,.18,length(c*vec2(1.05,.88))*(1.+fear*.45));a*=mix(1.,v,.62*vig);
    float n=h(vU*px+fract(time*7.3)*317.)-.5;a+=n*(.030+.035*fear)*(1.-.6*min(l,1.35));
    a=mix(a,vec3(.96,.93,.86),white);o=vec4(a*fade,1.);}`,{t:val(null),b:val(null),px:val(new THREE.Vector2()),exp:P.exp,toe:P.toe,sat:P.sat,fear:P.fear,shock:P.shock,fade:P.fade,white:P.white,bloom:P.bloom,time:P.t,tint:P.tint,warm:P.warm,vig:P.vig,drain:P.drain});
  this.rt=null;this.L=[];}
 size(w,h){if(this.w===w&&this.h===h)return;this.w=w;this.h=h;this.rt?.dispose();this.L.forEach(x=>x.dispose());const o={type:THREE.HalfFloatType,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,generateMipmaps:false};this.rt=new THREE.WebGLRenderTarget(w,h,{...o,samples:this.ms,depthBuffer:true});this.L=[];for(let i=0,a=w>>1,b=h>>1;i<this.n&&Math.min(a,b)>4;i++,a>>=1,b>>=1)this.L.push(new THREE.WebGLRenderTarget(a,b,{...o,depthBuffer:false}));}
 pass(m,t,cl){qd.material=m;const r=this.r;r.setRenderTarget(t);const a=r.autoClear;r.autoClear=cl!==false;r.render(sc,cam);r.autoClear=a;}
 render(out){let s=this.rt;const d=this.dn.uniforms,u=this.up.uniforms;this.L.forEach((t,i)=>{d.t.value=s.texture;d.px.value.set(1/s.width,1/s.height);d.th.value=i?0:1;this.pass(this.dn,t);s=t;});
  for(let i=this.L.length-1;i>0;i--){u.t.value=this.L[i].texture;u.px.value.set(1/this.L[i].width,1/this.L[i].height);u.k.value=.85;this.pass(this.up,this.L[i-1],false);}
  const f=this.fin.uniforms;f.t.value=this.rt.texture;f.b.value=this.L[0].texture;f.px.value.set(this.w,this.h);this.pass(this.fin,out||null);}
}
