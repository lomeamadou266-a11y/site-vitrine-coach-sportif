// Personnages et décors EAL FIT, dessinés image par image : dessine(t) avec t en secondes
const O='#ff7600',K='#141414',W='#fff',P='#7b4a2d',C=document.querySelector('canvas'),g=C.getContext('2d');let ink=K;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ez=x=>1-(1-cl(x))**3,pop=x=>{x=cl(x);return x<=0?0:1+2.2*(x-1)**3+1.2*(x-1)**2},S=Math.sin,PI=Math.PI;
const logo=new Image();logo.src='../logo.svg';
function L(p,w=10,c=ink,close,fill){g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));if(close)g.closePath();g.lineJoin=g.lineCap='round';if(fill){g.fillStyle=fill;g.fill()}if(w){g.lineWidth=w;g.strokeStyle=c;g.stroke()}}
function E(x,y,rx,ry=rx,fill,w=8,c=ink){g.beginPath();g.ellipse(x,y,rx,ry,0,0,2*PI);if(fill){g.fillStyle=fill;g.fill()}if(w){g.lineWidth=w;g.strokeStyle=c;g.stroke()}}
function R(x,y,w,h,r,fill,lw=8,c=ink){g.beginPath();g.roundRect(x,y,w,h,r);if(fill){g.fillStyle=fill;g.fill()}if(lw){g.lineWidth=lw;g.strokeStyle=c;g.stroke()}}
const at=(x,y,s,f,r=0)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(s,Math.abs(s));f();g.restore()};
function ik(a,b,l1,l2,d){let dx=b[0]-a[0],dy=b[1]-a[1],q=Math.min(Math.hypot(dx,dy),l1+l2-1)||1,h=Math.atan2(dy,dx);b=[a[0]+q*Math.cos(h),a[1]+q*S(h)];const k=Math.acos(cl((l1*l1+q*q-l2*l2)/(2*l1*q),-1,1));return[a,[a[0]+l1*Math.cos(h+d*k),a[1]+l1*S(h+d*k)],b]}
function membre(p,c,w){L(p,w+12);L(p,w,c)}
const halt=(x,y,s=1,r=0)=>at(x,y,s,()=>{L([[-45,0],[45,0]],12);R(-74,-32,30,64,8,O,6);R(44,-32,30,64,8,O,6)},r);
// x : milieu, y : sol, h : hauteur du bassin ajoutée, m : mains, p : pieds, v : visage
function perso({x,y,s=1,sens=1,h=0,lean=0,m=[[-95,-10],[95,-10]],p=[[-42,230],[42,230]],cd=[1,-1],gd=[1,-1],v={},shirt=O,coach=0,halteres=0,peau=P}){
 at(x,y-230*s,s*sens,()=>{const H=[0,h],e=[lean,h-185],T=[lean*1.25,h-310];
  for(const i of[0,1]){const q=ik([i?26:-26,h],p[i],118,118,gd[i]);membre(q,coach?'#4a4a4a':'#2f3b52',40);const f=q[2];R(f[0]-(v.profil?18:30),f[1]-16,v.profil?78:60,30,14,W,7)}
  const bras=i=>{const q=ik([e[0]+(i?62:-62),e[1]+20],[m[i][0],m[i][1]+h],95,95,cd[i]);membre(q,peau,30);L([q[0],[q[0][0]*.55+q[1][0]*.45,q[0][1]*.55+q[1][1]*.45]],50);L([q[0],[q[0][0]*.55+q[1][0]*.45,q[0][1]*.55+q[1][1]*.45]],38,shirt);if(halteres)halt(...q[2],.8);E(q[2][0],q[2][1],20,20,peau,6)};
  if(v.profil)bras(0);
  L([[T[0],T[1]+50],[e[0],e[1]]],44);L([[T[0],T[1]+50],[e[0],e[1]]],32,peau);
  L([[e[0]-66,e[1]],[e[0]+66,e[1]],[H[0]+50,H[1]+12],[H[0]-50,H[1]+12]],24,ink,1,shirt);L([[e[0]-66,e[1]],[e[0]+66,e[1]],[H[0]+50,H[1]+12],[H[0]-50,H[1]+12]],10,shirt,1,shirt);
  if(coach){g.save();g.scale(sens,1);g.drawImage(logo,e[0]*sens-52,e[1]+34,104,23);g.restore()}
  // tête
  const[a,b]=T,ex=(v.x||0)*12+(v.profil?20:0),ey=(v.y||0)*8;E(a-(v.profil?8:76),b+8,14,18,peau,7);if(!v.profil)E(a+76,b+8,14,18,peau,7);E(a,b,78,82,peau,9);
  g.save();g.beginPath();g.ellipse(a,b,78,82,0,0,2*PI);g.clip();g.fillStyle=coach?'#1c1310':'#0e0a08';g.beginPath();g.ellipse(a-(v.profil?14:0),b-62,96,coach?34:44,0,0,2*PI);g.fill();g.restore();E(a,b,78,82,0,9);
  const cl_=v.ferme;for(const i of[-1,1]){const X=a+i*28+ex;if(cl_)L([[X-13,b-2],[X,b+5],[X+13,b-2]],6,K);else{E(X,b-2,16,19,W,0);E(X+(v.x||0)*7,b-2+ey,8,9,K,0)}const z=(v.brow||0)*11;L([[X-15,b-30+(i<0?z:-z)],[X+15,b-30+(i<0?-z:z)]],7,'#0e0a08')}
  const M=v.bouche??1;g.beginPath();g.moveTo(a-24+ex,b+38-M*4);g.quadraticCurveTo(a+ex,b+38+M*24,a+24+ex,b+38-M*4);if(M>.9){g.closePath();g.fillStyle=W;g.fill()}g.lineWidth=7;g.lineCap='round';g.strokeStyle='#0e0a08';g.stroke();
  if(v.sueur)for(const i of[0,1]){const q=(v.sueur*1.3+i*.5)%1;at(a+(i?92:-92),b-30+q*70,1,()=>{g.globalAlpha=1-q;g.beginPath();g.moveTo(0,-20);g.quadraticCurveTo(18,8,0,12);g.quadraticCurveTo(-18,8,0,-20);g.fillStyle='#7cc7ff';g.fill()})}
  if(v.profil){bras(1)}else{bras(0);bras(1)}})}
const marche=(f,a=78)=>({p:[[S(f)*a,230-Math.max(0,Math.cos(f))*46],[-S(f)*a,230-Math.max(0,-Math.cos(f))*46]],m:[[-S(f)*85-10,-20],[S(f)*85+10,-20]],gd:[-1,-1],cd:[1,1],h:-Math.abs(S(f*1))*-6});
function sol(y=1450){L([[90,y],[990,y]],10)}
function rack(x,y){L([[x,y],[x,y-300]],12);L([[x+240,y],[x+240,y-300]],12);for(const k of[90,200,300]){L([[x,y-k],[x+240,y-k]],10);for(const j of[0,1,2])E(x+45+j*75,y-k-24,20,20,k==200?O:0,8)}}
function porte(x,y,o,mot){R(x,y-640,340,640,8,ink==W?'#2b2b2b':'#ffe3c8',10);R(x-20,y-760,380,96,10,O,8);g.fillStyle=K;g.font='italic 900 56px Montserrat';g.textAlign='center';g.fillText(mot||'SALLE',x+170,y-692);L([[x,y-640],[x+340*(1-o*.72),y-640+o*46],[x+340*(1-o*.72),y+o*40],[x,y]],10,ink,1,ink==W?'#444':W);const k=x+340*(1-o*.72)-34;E(k,y-300+o*40,12,12,O,6)}
function palmier(x,y,s,t){at(x,y,s,()=>{L([[0,0],[14,-190],[0,-380]],26);L([[0,0],[14,-190],[0,-380]],12,'#a8693a');for(let i=0;i<6;i++){const a=-PI*.05-i*PI*.18+S(t*1.4+i)*.03;g.beginPath();g.moveTo(0,-380);g.quadraticCurveTo(Math.cos(a)*110,-400+S(a)*120,Math.cos(a)*190,-330+S(a)*110);g.lineWidth=22;g.strokeStyle='#2f9e5b';g.lineCap='round';g.stroke()}})}
function horloge(x,y,r,a){E(x,y,r,r,ink==W?'#2b2b2b':W,10);L([[x,y],[x+S(a)*r*.7,y-Math.cos(a)*r*.7]],9,O);L([[x,y],[x+S(a/12)*r*.45,y-Math.cos(a/12)*r*.45]],11)}
function oeil(x,y,s,dx,dy){at(x,y,s,()=>{g.beginPath();g.moveTo(-70,0);g.quadraticCurveTo(0,-70,70,0);g.quadraticCurveTo(0,70,-70,0);g.fillStyle=W;g.fill();g.lineWidth=8;g.strokeStyle=O;g.stroke();E(dx*22,dy*12,22,22,K,0)})}
function texte(lignes,u,y=330,T=78){g.textAlign='left';g.font=`italic 900 ${T}px Montserrat`;let n=0;lignes.forEach((l,i)=>{let x=80;for(const m of l.split(' ')){const o=m[0]=='*',w=o?m.slice(1):m,k=ez((u-.12-n*.11)/.28);g.globalAlpha=k;g.fillStyle=o?(ink==W?O:O):ink;g.fillText(w,x,y+i*T*1.14+(1-k)*26);x+=g.measureText(w+' ').width;n++}});g.globalAlpha=1}
function baobab(x,y,s){at(x,y,s,()=>{const B='#a8795a',br=[[[-30,-330],[-150,-430],[-210,-420]],[[-20,-330],[-70,-500]],[[25,-330],[90,-500]],[[30,-330],[160,-440],[220,-410]]];br.forEach(b=>L(b,40));L([[-95,0],[-70,-180],[-50,-340],[50,-340],[70,-180],[95,0]],12,ink,1,B);br.forEach(b=>L(b,26,B));for(const p of[[-215,-425],[-75,-510],[95,-510],[225,-415],[0,-470]])E(p[0],p[1],62,38,'#2f9e5b',7)})}
function sel(x,y,s){at(x,y,s,()=>L([[-190,0],[-40,-150],[30,-160],[190,0]],9,ink,1,'#f4f6f8'))}
function etal(x,y,c){L([[x-120,y],[x-120,y-330]],10);L([[x+120,y],[x+120,y-330]],10);L([[x-170,y-320],[x,y-420],[x+170,y-320]],10,ink,1,c);R(x-140,y-150,280,60,8,'#a8693a');for(let i=0;i<5;i++)E(x-105+i*52,y-172,24,24,['#e2483d','#ffb347','#2f9e5b','#e2483d','#ffb347'][i],6)}
function moto(x,y,s,t){at(x,y,s,()=>{for(const X of[-150,165]){E(X,-62,62,62,'#333',12);E(X,-62,20,20,'#999',6);for(let i=0;i<3;i++){const a=t*14+i*PI/3;L([[X-Math.cos(a)*48,-62-S(a)*48],[X+Math.cos(a)*48,-62+S(a)*48]],4,'#bbb')}}L([[165,-62],[110,-240],[70,-250]],14);L([[-150,-62],[-30,-90],[60,-90],[125,-190]],18);L([[-190,-150],[-150,-185],[50,-185],[120,-200],[70,-110],[-60,-100]],9,ink,1,O);R(-170,-212,215,30,14,'#222',7);E(140,-205,20,24,'#fff3b0',6)})}
function theiere(x,y,s,t){at(x,y,s,()=>{R(-60,20,120,60,10,'#8a4b2a');for(let i=0;i<4;i++)E(-40+i*27,18,13,10,O,0);L([[52,-30],[100,-70]],18,ink);L([[52,-30],[100,-70]],8,'#3b7dd8');g.beginPath();g.arc(-56,-30,30,PI*.5,PI*1.5);g.lineWidth=12;g.strokeStyle=ink;g.stroke();R(-58,-70,116,84,30,'#3b7dd8');E(0,-78,14,10,O,6);for(const i of[0,1]){const q=(t*.6+i*.5)%1;g.globalAlpha=1-q;L([[100+S(q*8)*10,-85-q*70],[106-S(q*8)*10,-105-q*70]],8,ink)}g.globalAlpha=1})}
function foulard(x,y,s,c){at(x,y,s,()=>{E(0,0,86,46,c,8);E(58,-44,34,24,c,7);E(20,-52,34,24,c,7)})}
