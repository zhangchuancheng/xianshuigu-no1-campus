// Every site is a position on the public diagram. A safe position is found on arrival.
const stops=[
 {hot:'1',title:'东门',label:'校名石前',eye:[1055.18,581.53,1.688],target:[924.95,581.53,4.984],fov:39.68},
 {hot:'2',title:'北拱门',label:'穿过白楼',eye:[962.8,491.365,1.67],target:[906.94,491.365,4.08],fov:54},
 {hot:'3',title:'图书馆',label:'红石圆池',eye:[701.624,467.996,1.729],target:[727.69,401.432,7.736],fov:53},
 {hot:'4',title:'海棠花道',label:'北院主路',eye:[833.2,482.28,1.68],target:[641.78,489.21,3.447],fov:59},
 {hot:'5',title:'篮球场边小路',label:'三座石墩',eye:[641.78,484,1.66],target:[641.78,666,2.38],fov:54},
 {hot:'6',title:'体育馆',label:'从篮球场望去',eye:[605.44,611.81,1.69],target:[583.91,672,5.752],fov:50},
 {hot:'7',title:'池畔白桥',label:'南院柳塘',eye:[720.72,697.74,1.61],target:[752.37,692.77,1.8],fov:49},
 {hot:'8',title:'南院广场',label:'弧形柱廊',eye:[751.58,717.95,1.71],target:[763.58,742.3,2.43],fov:57},
 {hot:'9',title:'食堂与艺术厅',label:'食堂外楼梯',eye:[640.27,464.58,1.68],target:[609.91,411.92,4.313],fov:55.2},
 {hot:'0',title:'田径场',label:'跑道和看台',eye:[327.45,679.6,1.68],target:[316.03,547.72,.21],fov:57},
 {hot:'',title:'宿舍区',label:'宿舍楼之间',eye:[509.9,284.91,1.66],target:[247.6,282.45,5.94],fov:54},
 {hot:'',title:'重檐亭',label:'教学 A 区北庭',eye:[795.21,541.67,1.73],target:[774.38,544.24,3.819],fov:54},
 {hot:'',title:'槐花树下',label:'白花与球架',eye:[639.4,516.39,1.639],target:[636.17,518.13,2.055],fov:43},
 {hot:'',title:'海棠近景',label:'池边花枝',eye:[752.57,474.268,1.65],target:[751.992,472.578,1.883],fov:42},
 {hot:'',title:'北院水榭',label:'隔水看亭子',eye:[858.1,434.32,1.67],target:[792.1,435.62,1.51],fov:46},
 {hot:'',title:'柳下跌水',label:'南池东岸',eye:[795.16,695.52,1.678],target:[768.37,692.97,1.833],fov:43},
 {hot:'',title:'南拱门',label:'春联与石墩',eye:[940.31,667.25,1.635],target:[917.36,670.19,4.865],fov:60},
 {hot:'',title:'西看台上',label:'隔着球场看校园',eye:[289.08,534.62,1.664],target:[522,517,3.8],fov:42},
 {hot:'',title:'假山洞口',label:'穿洞到六角亭',eye:[754.12,442.4,1.64],target:[777,441.84,2.42],fov:55},
 {hot:'',title:'南院石柱',label:'五柱与圆窗',eye:[758.7974,667.1697,1.644],target:[747.0887,649.8327,4.1639],fov:52},
 {hot:'',title:'漏窗看柳',label:'东廊向池中望',eye:[863.3127,443.6213,1.64],target:[830.3127,448.1423,.952],fov:32.16}
];
// Label centres are taken from the same 33 numbered labels in the plan.
// Each includes a ground-level view of the building, to avoid landing against a wall.
const labelViews=[
  [1,817,582,54,816.04,520.52,816.51,563.91,4.79,56],
  [2,855.8,762.4,52,836.82,705.47,827.55,746.36,6.91,60],
  [3,281,734,48,281.03,688.30,281.03,728.70,6.85,72.6],
  [4,726.79,389.7,36,701.624,467.996,727.69,401.432,7.736,53],
  [5,858.91,393.13,36,805.82,452.36,852,409.64,8.715,54],
  [6,716,514,46,640.68,540.5,686.12,561.31,4.07,59],
  [7,962,430,36,973.24,437.95,915.34,446.06,4.83,58],
  [8,973,513,47,975.27,518.56,915.34,536.1,4.6,57],
  [9,973,646,47,970.12,652.65,915.34,627.64,4.77,58],
  [10,969,710,43,970.48,721.22,915.34,714.2,4.67,57],
  [11,488,312.15,41,491.65,343.4,491.77,326.39,3.37,61],
  [12,406.5,250.2,42,416.56,294.63,421.56,264.5,5.42,57],
  [13,383.45,312.35,41,390.11,344.18,390.98,326.6,3.16,62],
  [14,302.05,250.45,41,299.26,294.49,305.82,264.6,4.85,59],
  [15,154,282.62,42,289.17,283.54,234.47,286.39,5.42,53],
  [16,580,356,29,636.67,425.01,605.36,402.48,4.438,59],
  [17,516,231.5,55,479.17,263.75,490.57,221.62,2.618,54],
  [18,320,146.5,41,326.74,233.4,327.85,204.4,5.276,56],
  [19,162,201,60,299.71,215.84,289.96,183.32,3.262,57],
  [20,383.81,182.85,29,366.62,217.74,388.2,194.52,2.14,63],
  [21,573,447,36,638.53,481.76,594.19,452.87,3.06,53],
  [22,584,717,34,548.46,617.34,583.91,672,5.74,51],
  [23,415,488,42,495.45,612.1,395.7,391,3.32,54],
  [24,214,535,29,350.51,558.72,285.61,518.72,3.88,55],
  [25,574,572,41,551,513,579,642,2.46,56],
  [26,676.16,725.1,37,676.16,674,676.16,733.42,2.09,53],
  [27,255,401,48,324.18,373.16,291.51,362.76,2.14,52],
  [28,150,366,28,269.23,370.88,224.9,375.58,2.16,56],
  [29,780,303,68,779.86,372.45,793.69,352.42,2.09,53],
  [30,1054,550,35,1043.17,561.51,1013.46,547.22,3.04,52],
  [31,1050,585,34,1055.18,581.53,924.95,581.53,4.984,39.68],
  [32,444,750,41,431.12,644.55,440.12,731.04,9.053,52],
  [33,744,644,59,641.78,484,641.78,666,2.38,54]
];
// All offsets are relative to the original plate. A rebuild can change
// a building without accumulating round-off error in the next revision.
function layoutPoint(id,u,v,inverse=false){
  const spec=data.layout?.[String(id).padStart(2,'0')];
  if(!spec||!spec.delta.some(Boolean))return [u,v];
  const [x,y]=spec.pivot,[e,n,deg]=spec.delta;
  const a=deg*Math.PI/180*(inverse?-1:1),c=Math.cos(a),s=Math.sin(a);
  const a0=u-x-(inverse?e/scale:0),b0=v-y+(inverse?n/scale:0);
  return [x+a0*c-b0*s+(inverse?0:e/scale),y+a0*s+b0*c-(inverse?0:n/scale)];
}
function shiftViews(){
  const stopOwners=[31,'E1',4,null,33,22,'S6','S1',16,23,12,'N10',33,null,'N6','S7','E2',24,'N9','S2','N6'];
  for(const [i,obj] of stops.entries()){
    const code=stopOwners[i];
    if(code==null)continue;
    for(const t of [obj.eye,obj.target])[t[0],t[1]]=layoutPoint(code,t[0],t[1]);
  }
  // Walking straight from the flowering trees should lead to the lane,
  // clear of the lamp and bench in front of the library.
  [stops[3].target[0],stops[3].target[1]]=stops[4].eye;
  for(const v of labelViews){
    // The view of the lab is taken at the south end of the north garden bridge.
    [v[4],v[5]]=layoutPoint(v[0]===5?'N4':v[0],v[4],v[5]);
    [v[6],v[7]]=layoutPoint(v[0],v[6],v[7]);
  }
}
shiftViews();
const fenceLine=[[179.93,129.6],[306.1,139.04],[357.8,148.9],[419,171.89],[511.28,188.58],[531.92,187.92],[531.1,248.97],[663.88,278.49],[769.96,296.76],[949,313],[949,334],[968,345],[992,366],[1007,381],[1019.43,395],[1019.14,524],[1017.28,536.2],[1065,536.2],[1065,627.1],[1017.28,627.1],[958.24,799.68],[216.4,799.68],[197,366]].map(([u,v])=>[east(u),south(v)]);
const state={x:0,y:0,h:1.68,ground:.05,yaw:0,pitch:0,speed:0,fly:false,stride:0,step:0,walkFov:56,site:'东门',warmed:false};
const keys=new Set();
const util={atan2:Math.atan2,pi:Math.PI};
let joystick={x:0,z:0},locked=false,modal='',uiHidden=false,drag=null;
const spatial=(items,inflate)=>{
  const index=new Map();
  for(const r of items){
    const [x,y,w,d,c,s]=r;
    const dx=Math.abs(w*c)+Math.abs(d*s)+inflate;
    const dy=Math.abs(d*c)+Math.abs(w*s)+inflate;
    for(let u=Math.floor((x-dx)/5);u<=Math.floor((x+dx)/5);u++)
      for(let v=Math.floor((y-dy)/5);v<=Math.floor((y+dy)/5);v++){
        const k=u+v*1024;
        if(!index.has(k))index.set(k,[]);
        index.get(k).push(r);
      }
  }
  const empty=[];
  return (x,y)=>index.get(Math.floor(x/5)+Math.floor(y/5)*1024)||empty;
};
const wallsAt=spatial(data.walls,1),floorsAt=spatial(data.floor,.27);
function inside(x,y){
  let valid=false;
  for(let j=0,k=fenceLine.length-1;j<fenceLine.length;k=j++){
    const a=fenceLine[j],b=fenceLine[k];
    if((a[1]>y)!==(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])valid=!valid;
  }
  return valid;
}
// A map click chooses the upper walkway. While walking, use the level at
// the last footfall, so the two stair portals are traversable underneath.
function floorAt(x,y,from=Infinity){
  let z=.05;
  for(const [a,b,w,d,c,s,h,overhead] of floorsAt(x,y)){
    if(overhead&&h-from>1.82)continue;
    const u=x-a,v=y-b;
    if(Math.abs(u*c+v*s)<=w+.014&&Math.abs(v*c-u*s)<=d+.014)z=Math.max(z,h);
  }
  return z;
}
function fits(x,y,r=.28,foot){
  if(!inside(x,y))return false;
  for(const [a,b,w,d,c,s,kind] of wallsAt(x,y)){
    const u=x-a,v=y-b;
    const dx=Math.max(0,Math.abs(c*u+s*v)-w);
    if(dx>r)continue;
    const dy=Math.max(0,Math.abs(c*v-s*u)-d);
    if(dx*dx+dy*dy<r*r){
      // The stone terrace can extend over the water. Its solid guard rail
      // still stops the walker on all three exposed sides.
      if(kind==='pond'&&floorAt(x,y)>.385)continue;
      if(kind==='upperRail'&&(foot??floorAt(x,y))<2.5)continue;
      if(kind==='lowerPier'&&(foot??floorAt(x,y))>2.5)continue;
      return false;
    }
  }
  return true;
}
function clearSpot(x,y){
  if(fits(x,y,.41))return [x,y];
  for(let step=1;step<=105;step++){
    const r=step*.284,n=8*step;
    for(let i=0;i<n;i++){
      const a=i*2*Math.PI/n;
      if(fits(x+r*Math.cos(a),y+r*Math.sin(a),.41))return [x+r*Math.cos(a),y+r*Math.sin(a)];
    }
  }
  return null;
}
function move(dx,dy){
  if(state.fly){
    state.x=clamp(state.x+dx,east(85),east(1226));
    state.y=clamp(state.y+dy,south(-61),south(986));return true;
  }
  const prevX=state.x,prevY=state.y;
  const amount=Math.hypot(dx,dy);
  const n=Math.max(1,Math.ceil(amount/.095));
  for(let i=0;i<n;i++){
    const ox=state.x,oy=state.y,px=ox+dx/n,py=oy+dy/n;
    const h0=state.ground;
    const pass=(a,b)=>{
      const h1=floorAt(a,b,h0),dh=h1-h0;
      if(dh>=.365||dh<=-.71||!fits(a,b,.28,h1))return false;
      state.ground=h1;
      return true;
    };
    if(pass(px,py)){state.x=px;state.y=py;}
    else if(pass(px,oy)){state.x=px;}
    else if(pass(ox,py)){state.y=py;}
  }
  return Math.hypot(state.x-prevX,state.y-prevY)>.0001;
}
function setCamera(){
  const stride=prefersStill?0:Math.min(1,state.speed/2.3)*.014*Math.sin(state.stride);
  camera.position.set(state.x,state.h+stride,state.y);
  camera.rotation.set(state.pitch,-state.yaw,0,'YXZ');
}
function lookAt(tx,ty,tz){
  const dx=tx-state.x,dy=ty-state.y;
  state.yaw=Math.atan2(dx,-dy);
  state.pitch=Math.atan2(tz-state.h,Math.hypot(dx,dy));
}
function lookBy(dx,dy){
  const gain=.00222*camera.fov/55;
  state.yaw=(state.yaw+dx*gain)%(2*Math.PI);
  state.pitch=clamp(state.pitch-dy*gain,-1.55,1.528);
  frameBudget=2;
}
function resetInput(){
  keys.clear();state.speed=0;joystick.x=0;joystick.z=0;
}
function placeViewer(x,y,h,fly=false){
  const changed=state.fly!==fly;
  resetInput();state.fly=fly;
  if(changed)resize();
  state.x=x;state.y=y;state.stride=0;state.arrival=null;
  state.ground=fly?0:floorAt(x,y);
  state.h=h+state.ground;state.step=0;lastSun.x=1e4;
  frameBudget=4;
}
function visit(index,initial=false){
  const loc=stops[index];
  const [x,y]=clearSpot(east(loc.eye[0]),south(loc.eye[1]))||[east(640),south(485)];
  placeViewer(x,y,loc.eye[2]);
  state.site=loc.title;state.arrival={x,y,title:loc.title,gate:index===0};
  lookAt(east(loc.target[0]),south(loc.target[1]),loc.target[2]);
  state.walkFov=loc.fov;
  updateFov();setCamera();
  if(initial)return;
  markArrival(loc.title);updateMode();hideWelcome();
}
function updateFov(){
  if(state.fly){
    // In the aerial overview guarantee the width of the grounds on a
    // narrow display. Keep the ordinary walking lens independent of it.
    const factor=Math.max(1,(16/9)/camera.aspect);
    camera.fov=Math.min(105,360/Math.PI*Math.atan(Math.tan(state.walkFov*Math.PI/360)*factor));
  }else{
    // In a narrow window preserve both ends of the name stone at the gate.
    const ratio=Math.max(clamp(1.57/camera.aspect,1,1.44),state.arrival?.gate ? .94/camera.aspect : 0);
    camera.fov=Math.min(86,state.walkFov*ratio);
  }
  camera.updateProjectionMatrix();frameBudget=3;
}
let groundBeforeFlight;
function fly(){
  if(!state.fly){
    groundBeforeFlight={...state};
    // North up, matching the keyboard map. The east gate stays on the right.
    const tall=camera.aspect<1.073;
    const u=tall?607.14:587.32;
    placeViewer(east(u),south(tall?688.05:966.04),tall?373:257,true);
    lookAt(east(u),south(tall?478.96:545.98),.05);
    state.walkFov=tall?36.31:46.18;
    markArrival('校园上空');
  }else if(groundBeforeFlight){
    const saved=groundBeforeFlight;
    placeViewer(saved.x,saved.y,saved.h);
    Object.assign(state,saved,{speed:0,fly:false});
    lastSun.x=1e4;
    markArrival(state.site);
  }else{visit(0);return;}
  updateFov();setCamera();updateMode();hideWelcome();
}
function toLabel(id){
  const [,,, ,u,v,tx,ty,tz,fov]=labelViews[id-1];
  const spot=clearSpot(east(u),south(v));
  if(!spot){showMapNote('这里落不下脚，试试旁边的路');return;}
  const name=data.ids[id-1][1];
  placeViewer(...spot,1.64);state.walkFov=fov;
  state.arrival={x:spot[0],y:spot[1],title:name,gate:id===31};
  lookAt(east(tx),south(ty),tz);
  updateFov();setCamera();closePanel();markArrival(name);updateMode();hideWelcome();
}
function fromMap(u,v){
  let x=east(u),y=south(v);
  if(!fits(x,y,.18)){
    const id=wallsAt(x,y).find(([a,b,w,d,c,s,k,j])=>j&&Math.abs((x-a)*c+(y-b)*s)<=w&&Math.abs((y-b)*c-(x-a)*s)<=d);
    if(id){toLabel(id[7]);return;}
  }
  if(!inside(x,y)){showMapNote('请点校内的楼旁、操场或小路');return;}
  const pos=clearSpot(x,y);
  if(!pos){showMapNote('这里落不下脚，试试旁边的路');return;}
  const moving=Math.hypot(x-pos[0],y-pos[1])>.41;
  placeViewer(...pos,1.642);
  state.pitch=0;
  if(moving)lookAt(x,y,1.68);
  state.walkFov=56;
  state.site=nearestPlace();
  updateFov();setCamera();closePanel();markArrival(state.site);updateMode();hideWelcome();
}
// A long building may be much nearer than its centre marker. Keep
// track of the real wall faces and ignore trees, benches and railings.
const nearbyWalls=data.walls.filter(r=>r[6]==='wall'&&r[7]&&(r[7]<=22||r[7]>=27&&r[7]<=32));
function nearestPlace(){
  if(state.fly)return '校园上空';
  let x=inverseEast(state.x),y=inverseSouth(state.y);
  const over=(id,x0,y0,x1,y1)=>{
    const [u,v]=layoutPoint(id,x,y,true);
    return u>=x0&&u<=x1&&v>=y0&&v<=y1;
  };
  if(over(31,1004,535,1066,628))return '东门';
  if(over('E3',927,546,1004,618))return '东门广场';
  if(over(33,625,481,655,671))return '篮球场边小路';
  if(over(26,656.18,687,696.13,779.94))return '网球场（推测）';
  if(over(25,525,498,620,653))return '篮球场';
  if(over('E1',881,475,977,508))return '北拱门';
  if(over('E2',880,655,977,689))return '南拱门';
  if(over(23,306,349,519,709))return '田径场';
  if(over(24,274,383.44,305,685.80)||over(24,295,367,305,702))return '西看台';
  if(over(3,236,688,306,730))return '教学楼 C 区附近';
  if(over('N2',767,409.21,803,416.78))return '图书馆旁的廊架';
  if(over('N1',700,421,751,470))return '图书馆前圆池';
  if(x>706&&x<765&&y>=470&&y<=476)return '海棠花道';
  if(over('N5',826.32,412.53,867.95,418.6))return '临水长廊';
  if(over('N6',856,427,868,441))return '水榭';
  if(over('N6',859,441,870,448))return '东廊漏窗';
  if(over('N10',749,537,797,551))return 'A 楼北庭重檐亭';
  if(over('N7',851,451,862,461))return '池边飞檐亭';
  if(over('N8',780.6,436.83,790.35,449.33))return '池西六角亭';
  if(over('N9',765.33,430.4,780.6,451.2))return '假山洞';
  if(over('N9',750.9,436.4,765.33,448.2))return '假山洞口';
  if(over('N4',771,400,881,476))return '北院水池';
  if(over('S2',716.2,614,751.9,649.8))return '浮雕石柱';
  if(over('S3',773.6,701.58,787,714.5))return '池畔红柱亭';
  if(over('S6',744.03,675.83,751.39,710.56))return '白石拱桥';
  if(over('S7',756.32,679.84,796.75,704.54))return '南院假山跌水';
  if(over('S6',716.7,678.35,796.6,709.02))return '南院柳塘';
  if(over('S4',710,772,747.4,784))return '南院石廊';
  if(over('S5',830,612,868,619))return '南院长廊';
  if(over('S1',728,694,800,782))return '南院广场';
  if(x>655&&x<881&&y>476&&y<499)return '海棠花道';
  if(x>650&&x<879&&y>659&&y<684)return '南院主路';
  let best=30,nearest=0;
  for(const [a,b,w,d,c,s,,id] of nearbyWalls){
    const dx=state.x-a,dy=state.y-b;
    const du=Math.max(0,Math.abs(c*dx+s*dy)-w);
    const dv=Math.max(0,Math.abs(c*dy-s*dx)-d);
    if(du>=best||dv>=best)continue;
    const dist=Math.hypot(du,dv);
    if(dist<best){best=dist;nearest=id;}
  }
  if(!nearest)return '校园小径';
  if(best>5.7&&nearest>=11&&nearest<=15)return '宿舍区';
  return data.ids[nearest-1][1]+'附近';
}
function advance(dt){
  if(modal||!state.warmed)return false;
  const key=k=>keys.has(k)?1:0;
  const turn=key('ArrowRight')-key('ArrowLeft');
  const pitch=key('ArrowUp')-key('ArrowDown');
  state.yaw+=turn*dt*1.49;
  state.pitch=clamp(state.pitch+pitch*dt*1.07,-1.55,1.52);
  const front=key('KeyW')-key('KeyS')+joystick.z;
  const right=key('KeyD')-key('KeyA')+joystick.x;
  const up=state.fly?(key('KeyE')-key('KeyQ')+key('Space')):0;
  const len=Math.hypot(front,right,up);
  const sprint=keys.has('ShiftLeft')||keys.has('ShiftRight');
  const vel=state.fly?(sprint?54:21):(sprint?5.24:2.05);
  const speed=vel*Math.min(1,len);
  state.speed+=(speed-state.speed)*Math.min(1,dt*15);
  const cos=Math.cos(state.yaw),sin=Math.sin(state.yaw);
  let moved=false;
  if(len>0){
    const step=dt*state.speed/len;
    moved=move((sin*front+cos*right)*step,(sin*right-cos*front)*step);
    if(!state.fly&&moved)state.stride+=step*4.48;
    if(state.fly)state.h=clamp(state.h+step*up,2.5,394);
  }
  if(!state.fly){
    const target=state.ground+1.64;
    const dh=target-state.h;
    state.h+=dh*(1-Math.exp(-19*dt));
    if(Math.abs(dh)<.001)state.h=target;
  }
  state.step+=dt;
  if(state.step>.28&&len>0){
    state.step=0;
    // A short first step or strafe should not immediately rename the
    // place the user picked on the map, especially between two dorms.
    const p=state.arrival;
    if(p&&Math.hypot(state.x-p.x,state.y-p.y)>3.25)state.arrival=null;
    const now=state.arrival?.title??nearestPlace();
    if(now!==state.site){state.site=now;$('where').textContent=now;}
  }
  return !!(len||turn||pitch||state.speed>.02);
}
