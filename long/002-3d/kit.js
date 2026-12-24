import * as T from './three.module.js';
import {RoomEnvironment} from './RoomEnvironment.js';
import {RoundedBoxGeometry} from './RoundedBoxGeometry.js';
export {T};
export const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
document.body.appendChild(R.domElement);
R.shadowMap.enabled=true; R.shadowMap.type=T.PCFSoftShadowMap; R.toneMapping=T.ACESFilmicToneMapping; R.toneMappingExposure=1.05;
const pm=new T.PMREMGenerator(R); export const ENV=pm.fromScene(new RoomEnvironment(),.04).texture;
export const M=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.55,metalness:0,...o});
export const V=(c,o={})=>new T.MeshPhysicalMaterial({color:c,roughness:.38,clearcoat:.55,clearcoatRoughness:.25,...o});
export function mesh(g,m,x=0,y=0,z=0,p){const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;if(p)p.add(o);return o}
export const rbox=(w,h,d,r=.05)=>new RoundedBoxGeometry(w,h,d,2,Math.min(r,w/2.01,h/2.01,d/2.01));
export const box=(p,w,h,d,m,x,y,z,r=.04)=>mesh(rbox(w,h,d,r),m,x,y,z,p);
export const cyl=(p,r,h,m,x,y,z,r2)=>mesh(new T.CylinderGeometry(r2??r,r,h,20),m,x,y,z,p);
export const ball=(p,r,m,x,y,z)=>mesh(new T.SphereGeometry(r,28,20),m,x,y,z,p);
export function glow(p,c,i,x,y,z,g){const o=mesh(g,new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i}),x,y,z,p);o.castShadow=false;return o}
function swirlTex(){const c=document.createElement('canvas');c.width=c.height=512;const g=c.getContext('2d');g.fillStyle='#fff6ea';g.fillRect(0,0,512,512);g.lineCap='round';
 for(const [q,col] of [[0,'#7a4dff'],[Math.PI,'#ff5fb4']]){g.strokeStyle=col;g.lineWidth=46;g.beginPath();for(let k=0;k<=400;k++){const a=k/400*4.6*Math.PI+q,r=400*k/400;const x=256+r*Math.cos(a),y=256+r*Math.sin(a);k?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t}
const SW=swirlTex();
function capsule(r,l){const g=new T.CapsuleGeometry(r,l,6,16);g.translate(0,-l/2,0);return g}
// a vinyl toy person, 2 units tall. rig: head, arms, legs with elbows and knees
export function person(col,{hero=false,hair=null,pants=null,shirt=null,girl=false}={}){
 const g=new T.Group(),skin=V(col),dark=M('#15121f',{roughness:.3}),cl=shirt?V(shirt,{roughness:.8,clearcoat:0}):skin,pt=pants?V(pants,{roughness:.8,clearcoat:0}):skin,sh=V(hero?'#ff5a3c':'#f4f1ea');
 const hip=new T.Group();hip.position.y=.62;g.add(hip);
 const tor=new T.Group();hip.add(tor);
 const pts=[[0,-.06],[.17,-.05],[.215,.05],[.225,.2],[.235,.36],[.2,.48],[.1,.55],[0,.56]].map(a=>new T.Vector2(...a));
 const body=mesh(new T.LatheGeometry(new T.SplineCurve(pts).getPoints(24),32),cl,0,0,0,tor);body.scale.z=.8;
 const head=new T.Group();head.position.y=.86;tor.add(head);
 const HR=.36; ball(head,HR,skin,0,0,0);
 let sw=null;
 if(hero){const dome=new T.Mesh(new T.SphereGeometry(HR*1.012,40,18,0,Math.PI*2,0,Math.PI*.44),new T.MeshPhysicalMaterial({map:SW,roughness:.18,clearcoat:1,clearcoatRoughness:.08}));
  const p=dome.geometry.attributes.position,u=dome.geometry.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,.5+p.getX(i)/HR*.42,.5+p.getZ(i)/HR*.42);
  dome.castShadow=true;head.add(dome);sw=dome;const rim=mesh(new T.TorusGeometry(HR*.995,.02,10,48),dark,0,HR*.19,0,head);rim.rotation.x=Math.PI/2}
 if(hair){const hm=V(hair,{roughness:.6});const cap=mesh(new T.SphereGeometry(HR*1.03,32,18,0,Math.PI*2,0,Math.PI*.42),hm,0,.01,-.02,head);cap.rotation.x=-.25;
  if(girl){ball(head,.2,hm,0,.02,-.36);const t=mesh(capsule(.1,.3),hm,0,-.05,-.42,head);t.rotation.x=.25}else for(let k=0;k<6;k++){const s=mesh(new T.ConeGeometry(.1,.26,10),hm,Math.sin(k*1.05)*.17,HR*.95,Math.cos(k*1.05)*.15-.03,head);s.rotation.set(Math.cos(k*1.05)*.5,0,-Math.sin(k*1.05)*.5)}}
 const eyes=[],pup=[],brow=[],lids=[];
 for(const s of[-1,1]){const e=new T.Group();e.position.set(s*.125,-.005,HR*.9);head.add(e);const w=ball(e,.078,V('#ffffff',{roughness:.1,clearcoat:1}),0,0,0);w.scale.z=.5;const q=ball(e,.036,dark,0,0,.036);q.scale.z=.35;const hl=ball(q,.011,new T.MeshBasicMaterial({color:'#fff'}),.014,.016,.034);hl.castShadow=false;
  const b=mesh(new T.CapsuleGeometry(.014,.1,4,8),dark,0,.115,.02,e);b.rotation.z=Math.PI/2;eyes.push(e);pup.push(q);brow.push(b)}
 let mouth=mesh(new T.BufferGeometry(),dark,0,-.14,0,head);mouth.castShadow=false;const open=ball(head,.05,M('#5a1020',{roughness:.4}),0,-.15,HR*.92);open.scale.set(1,.1,.3);open.visible=false;let mk=null;
 function setMouth(c){const k=Math.round(c*20)/20;if(k===mk)return;mk=k;const P=[];for(let i=0;i<=8;i++){const a=(i/8-.5)*2,x=a*.085,y=k*.055*(a*a-.5);P.push(new T.Vector3(x,y,Math.sqrt(Math.max(.01,HR*HR-x*x-(y-.14)**2))+.004))}mouth.geometry.dispose();mouth.geometry=new T.TubeGeometry(new T.CatmullRomCurve3(P),12,.012,6)}
 const limb=(parent,x,y,z,r,a,b,m1,m2,foot)=>{const A=new T.Group();A.position.set(x,y,z);parent.add(A);mesh(capsule(r,a),m1,0,0,0,A);const B=new T.Group();B.position.y=-a;A.add(B);mesh(capsule(r*.86,b),m2,0,0,0,B);if(foot){const f=mesh(rbox(.17,.11,.29,.05),sh,0,-b-.055,.055,B)}else ball(B,r*1.25,skin,0,-b-.02,0);return[A,B]};
 const aL=limb(tor,-.245,.43,0,.066,.22,.2,cl,skin),aR=limb(tor,.245,.43,0,.066,.22,.2,cl,skin),lL=limb(hip,-.11,0,0,.082,.27,.22,pt,skin,1),lR=limb(hip,.11,0,0,.082,.27,.22,pt,skin,1);
 // muscle: 0 = thin, 1 = strong. the shirt widens at chest and shoulders, arms and legs get thicker
 const bp=body.geometry.attributes.position,b0=bp.array.slice(),ex=[];
 const add=(p,m,r,x,y,z,sx,sy,sz)=>{const q=ball(p,r,m,x,y,z);q.scale.set(sx,sy,sz);q.userData={x,y,z,sx,sy,sz};q.visible=false;ex.push(q);return q};
 for(const s of[-1,1]){const A=s>0?aR:aL;add(tor,cl,.165,s*.118,.395,.175,1.02,.6,.4);add(A[0],cl,.112,0,-.005,0,1.05,1.05,1.05);add(A[0],cl,.092,0,-.125,.03,1,1.3,1);add(A[1],skin,.066,0,-.05,0,1.05,1.3,1.05);add(tor,cl,.1,s*.13,.5,-.02,1.25,.6,.8)}
 let mm=-1;
 const o={g,hip,tor,head,sw,skin,
  muscle(m){m=Math.max(0,Math.min(1,m));if(Math.abs(m-mm)<.004)return;mm=m;const S=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
   for(let i=0;i<bp.count;i++){const y=b0[i*3+1],w=S(.08,.4,y),lo=1-S(.0,.2,y);bp.array[i*3]=b0[i*3]*(1-.06*(1-m)+m*(.62*w-.04*lo));bp.array[i*3+2]=b0[i*3+2]*(1-.08*(1-m)+m*.38*w)}bp.needsUpdate=true;body.geometry.computeVertexNormals();
   for(const [L,s] of[[aL,-1],[aR,1]]){L[0].position.x=s*(.245-.012*(1-m)+.135*m);const u=.84+.78*m,f=.86+.62*m;L[0].children[0].scale.set(u,1,u);L[1].children[0].scale.set(f,1,f);L[1].children[1].scale.setScalar(1+.22*m)}
   for(const L of[lL,lR]){const u=.9+.42*m;L[0].children[0].scale.set(u,1,u);L[1].children[0].scale.set(.92+.3*m,1,.92+.3*m)}lL[0].position.x=-.11-.03*m;lR[0].position.x=.11+.03*m;
   const e=S(.12,1,m);ex.forEach(q=>{const d=q.userData;q.visible=m>(q.parent===tor?.3:.12);q.scale.set(d.sx*(.55+.5*e),d.sy*(.55+.5*e),d.sz*(.55+.5*e));if(q.parent===tor){q.position.x=d.x*(1+.22*e);q.position.z=d.z*(.62+.38*e)}});head.position.y=.86+.03*m},
  flex(v=1){for(const [L,s] of[[aL,-1],[aR,1]]){L[0].rotation.set(0,0,s*(.12+1.38*v));L[1].rotation.set(0,0,s*1.95*v)}},shoe(c){sh.color.set(c)},
  face(m,talk=0,t=0){const c={happy:1,sad:-1,n:.15,sly:.6,angry:-.7,shock:-.3,tired:-.4}[m]??0;setMouth(c);const bz={happy:[.0,.02],sad:[-.35,.01],n:[0,0],sly:[.2,-.01],angry:[.45,-.03],shock:[-.2,.05],tired:[-.2,-.03]}[m]??[0,0];brow.forEach((b,i)=>{b.rotation.z=Math.PI/2+(i?1:-1)*bz[0];b.position.y=.115+bz[1]});
   const bl=((t+1.7)%3.3)<.12?.12:(m=='tired'?.55:1);eyes.forEach(e=>e.scale.y=bl*(m=='shock'?1.2:1));open.visible=talk>0;mouth.visible=!open.visible;if(talk)open.scale.set(1,.35+.75*Math.abs(Math.sin(t*15)),.3)},
  look(x,y){pup.forEach(p=>p.position.set(x*.03,y*.03,.036))},
  arm(i,a,b=0,out=0){const L=i?aR:aL;L[0].rotation.set(-a,0,(i?1:-1)*(.12+out));L[1].rotation.set(-b,0,0)},
  leg(i,a,b=0){const L=i?lR:lL;L[0].rotation.x=-a;L[1].rotation.x=b},
  stand(t){hip.position.y=.62;hip.rotation.set(0,0,0);tor.rotation.set(0,0,0);tor.scale.set(1,1+.008*Math.sin(t*2.5),1);head.rotation.set(0,0,0);this.leg(0,0);this.leg(1,0);this.arm(0,.05,.15);this.arm(1,.05,.15)},
  run(p,s=1){for(const i of[0,1]){const q=p+(i?Math.PI:0);this.leg(i,.75*s*Math.sin(q)+.12,s*(.35+.85*Math.max(0,Math.cos(q))));this.arm(i,-.8*s*Math.sin(q),1.3*s+.1)}hip.position.y=.63+.05*s*Math.abs(Math.sin(p));tor.rotation.x=.16*s;tor.rotation.y=.12*s*Math.sin(p);head.rotation.x=-.1*s},
  walk(p){for(const i of[0,1]){const q=p+(i?Math.PI:0);this.leg(i,.42*Math.sin(q),.45*Math.max(0,Math.cos(q)));this.arm(i,-.4*Math.sin(q),.25)}hip.position.y=.615+.02*Math.abs(Math.cos(p))}};
 o.muscle(hero?0:.12);o.stand(0);o.face('n');return o}
export function scene(bg,o={}){const s=new T.Scene();s.background=new T.Color(bg);s.environment=ENV;s.environmentIntensity=o.env??.35;if(o.fog)s.fog=new T.Fog(o.fogc??bg,o.fog[0],o.fog[1]);return s}
export function sun(s,c,i,x,y,z,size=6,m=1024){const l=new T.DirectionalLight(c,i);l.position.set(x,y,z);l.castShadow=true;l.shadow.mapSize.set(m,m);const k=l.shadow.camera;k.left=k.bottom=-size;k.right=k.top=size;k.near=.5;k.far=40;l.shadow.bias=-.0006;l.shadow.normalBias=.02;l.shadow.radius=4;s.add(l);s.add(l.target);return l}
export function spot(s,c,i,x,y,z,tx,ty,tz,a=.6,m=1024){const l=new T.SpotLight(c,i,30,a,.6,1.6);l.position.set(x,y,z);l.target.position.set(tx,ty,tz);l.castShadow=true;l.shadow.mapSize.set(m,m);l.shadow.bias=-.0008;l.shadow.normalBias=.02;l.shadow.radius=5;s.add(l);s.add(l.target);return l}
