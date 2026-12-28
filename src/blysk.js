// Błysk na rzeczach, które można zabrać: krótki refleks widoczny z daleka, zimny na szkle, ciepły na metalu i papierze
import * as THREE from 'three';
import {U} from './gl.js';
export const ZIMNY=[.62,.80,1.],CIEPLY=[1.,.74,.38];
const VS=`in vec3 c;in vec3 q;uniform float h,uT;out float vS;out vec3 vC;void main(){vec4 v=modelViewMatrix*vec4(position,1.);v.xyz*=1.-.05/max(.3,length(v.xyz));gl_Position=projectionMatrix*v;float d=length(v.xyz),s=fract(position.x*7.31+position.z*3.17);vC=c;
 vS=(.16+.84*pow(max(0.,sin(uT*1.25+s*6.28)),14.)+.3*pow(max(0.,sin(uT*2.9+s*17.)),30.))*(1.-smoothstep(q.x*.7,q.x,d))*q.z*smoothstep(.55,1.3,d);
 if(vS<.004||abs(position.y-cameraPosition.y)>2.9)gl_Position=vec4(2.,2.,2.,1.);gl_PointSize=clamp(h*.105*q.y/max(.5,d),10.,96.);}`;
const FS=`precision highp float;in float vS;in vec3 vC;out vec4 o;void main(){vec2 q=abs(gl_PointCoord*2.-1.);float a=exp(-q.x*30.)*exp(-q.y*4.6)+exp(-q.y*30.)*exp(-q.x*4.6)+.8*exp(-dot(q,q)*60.);a*=smoothstep(1.,.75,max(q.x,q.y));o=vec4(vC*a*vS*.62,0.);}`;
export class Blysk{
 constructor(G){this.G=G;this.L=[];this.m=null;this.t=0;}
 // o: c kolor, r zasięg w metrach, s wielkość, if: kiedy widać (np. tylko w świetle lampy)
 add(x,y,z,o={}){const k={p:[x,y,z],c:o.c||CIEPLY,r:o.r||12,s:o.s||1,if:o.if,v:o.if?0:1};this.L.push(k);this.nowe();return k;}
 rm(k){const i=this.L.indexOf(k);if(i>=0){this.L.splice(i,1);this.nowe();}}
 czysc(){this.L.length=0;this.nowe();}
 nowe(){const G=this.G;if(this.m){G.sc.remove(this.m);const i=G.fxs.indexOf(this.m);if(i>=0)G.fxs.splice(i,1);this.m.geometry.dispose();this.m.material.dispose();this.m=null;}const n=this.L.length;if(!n)return;
  const g=new THREE.BufferGeometry(),A=(k,f)=>g.setAttribute(k,new THREE.BufferAttribute(new Float32Array(this.L.flatMap(f)),3));A('position',k=>k.p);A('c',k=>k.c);A('q',k=>[k.r,k.s,k.v]);
  const m=this.m=new THREE.Points(g,new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{uT:U.uT,h:{value:G.post.h}},vertexShader:VS,fragmentShader:FS}));m.frustumCulled=false;m.renderOrder=6;G.sc.add(m);G.fxs.push(m);}
 tick(dt){if(!this.m)return;this.m.material.uniforms.h.value=this.G.post.h;let z=0;const a=this.m.geometry.attributes.q;for(let i=0;i<this.L.length;i++){const k=this.L[i];if(!k.if)continue;const v=k.v+((k.if()?1:0)-k.v)*Math.min(1,dt*5);if(Math.abs(v-k.v)>.0005){k.v=v;a.array[i*3+2]=v;z=1;}}if(z)a.needsUpdate=true;}
}
