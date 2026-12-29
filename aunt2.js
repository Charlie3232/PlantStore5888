/* 阿姨的造型：圓臉、泡麵頭、痣、有福氣的身形。形狀和臉是事先算好的（people.json 裡的 a2），這裡只負責裝上去。
   TALL 是身高比例：越小越矮 */
const TALL=.86;
function AUNT2(T,o,TT,D){const b64=s=>{const b=atob(s),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);return a.buffer},f16=e=>{const q=new Int16Array(b64(e.b)),r=new Float32Array(q.length);for(let i=0;i<q.length;i++)r[i]=q[i]/32767*e.k;return r},PI=Math.PI,put=(e,d)=>{e.position.fromArray(d.p);e.quaternion.fromArray(d.q);e.scale.fromArray(d.s)};
 const M=[];o.s.traverse(m=>{if(m.isSkinnedMesh)M.push(m)});if(M.length!==D.m.length||M.some((m,i)=>m.geometry.attributes.position.count!==D.m[i].n))return false;
 M.forEach((m,i)=>{const d=D.m[i],g=m.geometry;g.setAttribute('aB',g.attributes.position.clone());const n=new Int8Array(b64(d.q)),N=new Float32Array(n.length);for(let j=0;j<n.length;j++)N[j]=n[j]/127;g.setAttribute('position',new T.BufferAttribute(f16(d.p),3));g.setAttribute('normal',new T.BufferAttribute(N,3));m.visible=d.v;if(d.r){g.setAttribute('aR',new T.BufferAttribute(f16(d.r),4));g.setAttribute('aZ',new T.BufferAttribute(f16(d.z),1))}g.computeBoundingSphere()});
 M[D.hi].material.normalScale.setScalar(.62);const B=n=>o.bone['Bip01_'+n],grp=n=>B(n).children.filter(c=>c.isGroup);
 /* 衣服整件用算的畫：每個點記住衣服攤平時的位置 aB，滾邊、拉鍊、腰帶都是公式，貼多近都是利的 */
 const paint=(m,key,at,vs,fs,un)=>{const q=m.material;q.onBeforeCompile=s=>{Object.assign(s.uniforms,un||{});s.vertexShader=at+'\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n'+vs);s.fragmentShader=at.replace(/attribute [^;]+;/g,'')+(un?'uniform sampler2D dT;':'')+`
float aa(float e,float x){float w=fwidth(x)*.75+1e-5;return smoothstep(e-w,e+w,x);}
float bd(float a,float b,float x){return aa(a,x)*(1.-aa(b,x));}
const vec3 YL=vec3(.99,.565,.013),RD=vec3(.53,.007,.013),WT=vec3(.83,.82,.79),NV=vec3(.012,.018,.045);
`+s.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n{'+fs+'}')};q.customProgramCacheKey=()=>key;q.needsUpdate=true};
 {const m=M[D.ti],g=m.geometry,P=g.attributes.aB,n=P.count,ix=g.index.array,id=new Int32Array(n),mp=new Map,E=new Map,V3=[];for(let i=0;i<n;i++){const k=Math.round(P.getX(i)*1e4)+','+Math.round(P.getY(i)*1e4)+','+Math.round(P.getZ(i)*1e4);let q=mp.get(k);if(q===undefined){q=mp.size;mp.set(k,q);V3.push([P.getX(i),P.getY(i),P.getZ(i)])}id[i]=q}
  for(let j=0;j<ix.length;j+=3)for(let e=0;e<3;e++){const a=id[ix[j+e]],b=id[ix[j+(e+1)%3]],k=a<b?a*1e5+b:b*1e5+a;E.set(k,(E.get(k)||0)+1)}
  const nk=[],ar=[];for(const[k,c]of E)if(c===1){const a=V3[Math.floor(k/1e5)],b=V3[k%1e5];if(a[1]>1.2)(Math.abs(a[0])>.15?ar:nk).push([a,b])}
  const ds=(p,L)=>{let m=9;for(const[a,b]of L){const x=b[0]-a[0],y=b[1]-a[1],z=b[2]-a[2],t=Math.max(0,Math.min(1,((p[0]-a[0])*x+(p[1]-a[1])*y+(p[2]-a[2])*z)/(x*x+y*y+z*z||1))),u=a[0]+x*t-p[0],v=a[1]+y*t-p[1],w=a[2]+z*t-p[2];m=Math.min(m,u*u+v*v+w*w)}return Math.sqrt(m)},A=new Float32Array(n*2),C=new Map;for(let i=0;i<n;i++){let q=C.get(id[i]);if(!q){const p=V3[id[i]];q=p[1]<1.15?[.3,.3]:[ds(p,nk),ds(p,ar)];C.set(id[i],q)}A[i*2]=q[0];A[i*2+1]=q[1]}g.setAttribute('aD',new T.BufferAttribute(A,2));
  const L=TT.a2_let;L.flipY=false;L.anisotropy=16;L.colorSpace=T.NoColorSpace;L.needsUpdate=true;m.material.map=null;m.material.roughness=.85;
  paint(m,'aunt3','attribute vec4 aR;attribute float aZ;attribute vec3 aB;attribute vec2 aD;varying vec4 vR;varying float vZ;varying vec3 vB;varying vec2 vD;','vR=aR;vZ=aZ;vB=aB;vD=aD;',`
float ax=abs(vB.x),fr=smoothstep(-.075,-.055,vB.z);
/* 領口：前面 V 字、後面跟著圓領 */
float dv=mix(.2,(ax-.088*clamp((vB.y-1.268)/.182,0.,1.))*mix(1.,.9,step(1.268,vB.y)),fr),d=min(vD.x-.013,dv);
vec3 c=YL;c=mix(c,RD,1.-aa(.0205,d));c=mix(c,WT,1.-aa(.0145,d));c=mix(c,RD,1.-aa(.0065,d));c=mix(c,WT,1.-aa(0.,d));c=mix(c,RD,(1.-aa(0.,d))*(1.-aa(.011,vD.x)));
/* 拉鍊 */if(vB.y<1.268&&vB.z>-.05)c=mix(c,vec3(.06,.05,.05),1.-aa(.0016,ax));
/* 袖口滾邊、下擺、腰帶 */
float hy=vR.y-.055*vZ;if(hy<.929&&vB.y<1.05)discard;float yy=vB.y-1.37,zz=vB.z+.07,as=ax-(.1841-.2302*yy+.001*zz+3.353*yy*yy-.4307*zz*zz-.228*yy*zz);/* 袖口：攤平時的一個曲面，切得很齊 */if(as>-.0048)discard;c=mix(c,RD,aa(-.0155,as));c=mix(c,RD,1.-aa(.940,hy));c=mix(c,NV,bd(.955,.981,hy));
/* 字 */
float b=step(vZ,0.),u=b>.5?vR.z:vR.x;vec2 q=b>.5?vec2(860.+u*3000.,(1.385-vR.y)*3000.):vec2((u<0.?110.:330.)+(u-(u<0.?-.098:.098))*3000.,(1.275-vR.y)*3000.);
float hx=b>.5?390.:108.,cx=b>.5?860.:(u<0.?110.:330.);vec2 q2=q/vec2(1280.,832.),gx=dFdx(vec2(u,vR.y))*vec2(3000./1280.,-3000./832.),gy=dFdy(vec2(u,vR.y))*vec2(3000./1280.,-3000./832.);float l=textureGrad(dT,q2,gx,gy).r;if(abs(q.x-cx)<hx&&q.y>4.&&q.y<828.)c=mix(c,RD,smoothstep(.3,.7,l));
diffuseColor.rgb=c;`,{dT:{value:L}})}
 /* 袖子：紅線、白邊、花布的交界 */
 paint(M[0],'aunt3b','attribute vec3 aB;varying vec3 vB;','vB=aB;',`
vec3 p=vec3(abs(vB.x),vB.yz);const vec3 S=vec3(.1721,1.38,-.0605),E=vec3(.3589,1.2099,-.0628),H=vec3(.5244,1.0631,.0306);float t1=dot(p-S,normalize(E-S)),t2=dot(p-E,normalize(H-E))+.25265,m=mix(t1,t2,smoothstep(.235,.27,t1));
if(p.x<.15&&p.y>.1&&p.y<1.33)discard;if(p.x>.17&&m>.2&&m<.54){vec3 c=diffuseColor.rgb;c=mix(c,WT,bd(.205,.2905,m));c=mix(c,RD,bd(.247,.263,m));c=mix(c,WT,bd(.480,.536,m));diffuseColor.rgb=c;}`);
 /* 褲子：白條 */
 paint(M[4],'aunt3p','attribute vec3 aB;varying vec3 vB;','vB=aB;',`
float zc=mix(-.046,-.019,clamp((vB.y-.036)/.929,0.,1.)),xc=mix(.125,.105,clamp((vB.y-.036)/.929,0.,1.)),d=abs(vB.z-zc);vec3 c=vec3(.0075,.008,.014);if(abs(vB.x)>xc+.01){c=mix(c,WT,1.-aa(.0125,d));c=mix(c,RD,1.-aa(.0035,d));}diffuseColor.rgb=c;`);
 /* 帽子、毛巾、腰包跟著新的身形 */
 put(grp('Head')[0],D.hat);{const a=grp('Neck')[0].children[0].geometry;a.attributes.position.array.set(f16(D.tow));a.attributes.position.needsUpdate=true;a.computeVertexNormals()}
 D.pel[0].forEach((d,i)=>put(grp('Pelvis')[0].children[i],d));grp('Pelvis')[0].children[2].visible=false;/* 腰帶改畫在背心上，不會浮起來 */
 {const e=new T.Mesh(new T.SphereGeometry(1,20,14),new T.MeshStandardMaterial({color:'#07080d',roughness:.9}));put(e,D.blob[0]);B('Pelvis').add(e)}
 /* 泡麵頭 */
 {const h=new T.Group;put(h,D.hair);B('Head').add(h);const y0=.125,y1=-.045,a0=1.02,out=.004,rx=.096,rz=.1,cz=-.006,puff=.03,sh=(k,q0,mat,ph)=>{const nu=104,nv=28,p=[],uv=[],ix=[];for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const u=i/nu,v=j/nv,a=a0+(2*PI-2*a0)*u,ed=Math.pow(Math.min(1,Math.min(u,1-u)*9),.6),pr=Math.pow(Math.sin(Math.min(1,.12+v*.96)*PI),.55),b=.0088*(Math.abs(Math.sin(a*8.5+Math.sin(v*9)*1.1+.3*Math.sin(ph)))*Math.abs(Math.sin(v*13+Math.sin(a*7)*.9))-.35)*1.7,q=(out+puff*pr+q0+b)*(.35+.65*ed)-(1-ed)*.006,y=y0+(y1-y0-q0*.9)*v+.004*Math.sin(a*9+ph)*v;p.push(Math.sin(a)*(rx+q),y,cz+Math.cos(a)*(rz+q));uv.push(a*k*1.05,v*k*.62*(y0-y1)/.14+ph*.13);if(i<nu&&j<nv){const m=j*(nu+1)+i;ix.push(m,m+nu+1,m+1,m+1,m+nu+1,m+nu+2)}}const G=new T.BufferGeometry;G.setAttribute('position',new T.Float32BufferAttribute(p,3));G.setAttribute('uv',new T.Float32BufferAttribute(uv,2));G.setIndex(ix);G.computeVertexNormals();const e=new T.Mesh(G,mat);e.castShadow=!ph;e.receiveShadow=true;h.add(e)},mm=(n,at)=>{const t=TT['a2_h'+n];t.wrapS=t.wrapT=T.RepeatWrapping;t.flipY=true;t.needsUpdate=true;return new T.MeshStandardMaterial({map:t,alphaTest:at,side:T.DoubleSide,roughness:.68,envMapIntensity:.8})};
  sh(1,-.004,new T.MeshStandardMaterial({color:new T.Color('#4a352c').multiplyScalar(.45),side:T.DoubleSide,roughness:.9}),0);sh(1,0,mm(0,.35),0);sh(1.07,.0035,mm(1,.4),1.7);sh(.95,.0068,mm(2,.45),3.9)}
 /* 手臂被肚子撐開一點：每一格動作算完再轉出去，後面打人、搬東西的姿勢會蓋過去 */
 D.arm.forEach((a,i)=>B(['L','R'][i]+'_UpperArm').position.fromArray(a));
 const F=new T.Vector3,w=new T.Quaternion,pq=new T.Quaternion,iq=new T.Quaternion,mu=o.mx.update;o.mx.update=dt=>{const r=mu(dt),y=o.g.rotation.y;F.set(Math.sin(y),0,Math.cos(y));for(const[n,s]of[['L',1],['R',-1]])for(const[bn,q]of[['UpperArm',.27],['Forearm',-.1485]]){const b=B(n+'_'+bn);b.parent.updateWorldMatrix(true,false);b.parent.getWorldQuaternion(pq);w.setFromAxisAngle(F,s*q);b.quaternion.premultiply(iq.copy(pq).invert().multiply(w).multiply(pq))}return r};
 o.g.scale.setScalar(TALL);o.g.updateMatrixWorld(true);return true}
