function loading(value){$('ink').style.width=value+'%';}
let noticeTimer=0,entry=null,focusBefore=null,showLeft=false;
const coarse=matchMedia('(pointer: coarse)').matches;
function note(text,ms=2400){
  clearTimeout(noticeTimer);$('notice').textContent=text;$('notice').classList.add('show');
  noticeTimer=setTimeout(()=>$('notice').classList.remove('show'),ms);
}
function hideWelcome(){$('welcome').classList.add('gone');$('welcome').inert=true;}
function markArrival(k){state.site=k;$('where').textContent=k;clearTimeout(noticeTimer);$('notice').classList.remove('show');}
function updateMode(){$('mode').textContent=state.fly?'返回':'俯瞰';$('fly').title=state.fly?'返回行走（F）':'切换俯瞰（F）';}
function heading(){
  $('compassTurn').setAttribute('transform','rotate('+(-state.yaw*180/Math.PI)+' 28 28)');
}
function release(){if(document.pointerLockElement)document.exitPointerLock();}
function lock(){
  if(coarse||modal)return;
  const view=$('scene');
  try{view.requestPointerLock()?.catch(()=>note('拖动画面也可以转向'));}
  catch{note('按住鼠标拖动即可转向');}
}
function showMapNote(label){$('mapNote').textContent=label;}
function updateMarker(){
  const x=inverseEast(state.x),y=inverseSouth(state.y);
  $('livepin').hidden=state.fly||x<70||x>1110||y<0||y>886;
  $('livepin').style.left=((x-70)/1040)*100+'%';
  $('livepin').style.top=y/886*100+'%';
  $('needle').style.transform='rotate('+state.yaw+'rad)';
  const items=Array.from($('places').children);
  items.forEach((el,i)=>el.classList.toggle('active',!state.fly&&Math.hypot(x-stops[i].eye[0],y-stops[i].eye[1])<9));
}
function openPanel(which){
  release();resetInput();entry=null;drag=null;
  if(modal===which){closePanel();return;}
  if(!modal)focusBefore=document.activeElement;
  modal=which;
  $('hud').inert=true;$('scene').inert=true;
  $('shade').hidden=false;
  $('atlas').hidden=which!=='atlas';
  $('help').hidden=which!=='help';
  if(which==='atlas'){
    updateMarker();
    showMapNote(state.fly?'点图中的校园位置，就能在地面继续走。':(coarse?'点编号去楼前。点空地换位置，红箭头指朝向。':'点图上编号看建筑，点空地可到达。红箭头指朝向，列表数字是快捷键。'));
  }
  if(which==='help')updateQuality();
  $(which).querySelector('.close').focus({preventScroll:true});
}
function closePanel(){
  if(!modal)return;
  $('shade').hidden=true;$(modal).hidden=true;
  $('hud').inert=false;$('scene').inert=false;
  modal='';frameBudget=2;
  if(focusBefore&&!focusBefore.closest('[inert]'))focusBefore.focus({preventScroll:true});
  else $('scene').focus({preventScroll:true});
}
function pick(i){entry=null;closePanel();visit(i);}
function updateQuality(){
  document.querySelectorAll('[data-q]').forEach(b=>b.setAttribute('aria-pressed',Number(b.dataset.q)===settings.quality?'true':'false'));
}
function hideHud(){
  uiHidden=!uiHidden;
  document.body.classList.toggle('clean',uiHidden);
  $('hud').inert=uiHidden;
}
function begin(){
  hideWelcome();$('scene').focus({preventScroll:true});lock();
  if(state.fly)return;
  // Stand in the right-hand entrance. The sign directly in front is solid granite.
  const [u,v]=layoutPoint(31,1033.24,568.34),[x,y]=layoutPoint(31,933,568.34);
  const point = clearSpot(east(u),south(v));
  if(point){
    placeViewer(...point,1.64);
    lookAt(east(x),south(y),3.57);
    state.walkFov=57;
    updateFov();setCamera();markArrival('东门广场');
  }
  note(coarse?'左侧移动，右侧拖动转向':'按 W 进校，按 M 找楼，按 F 俯瞰',3400);
}
function setupControls(){
  drawDiagram();
  const canvas=$('scene');
  $('begin').onclick=begin;
  $('fly').onclick=()=>{fly();if(state.fly)note(coarse?'左侧移动，拖动转向，点返回落地':'W A S D 移动，E 升高，Q 降低，F 返回',3500);};
  $('openMap').onclick=()=>openPanel('atlas');
  $('openHelp').onclick=()=>openPanel('help');
  $('full').onclick=async()=>{
    try{
      if(document.fullscreenElement)await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    }catch{note('当前浏览器未允许全屏');}
  };
  document.querySelectorAll('.close').forEach(el=>el.onclick=closePanel);
  document.querySelectorAll('[data-q]').forEach(el=>el.onclick=()=>{changeQuality(Number(el.dataset.q));updateQuality();});
  $('shade').onclick=e=>{if(e.target===$('shade'))closePanel();};
  for(const [i,s] of stops.entries()){
    const btn=document.createElement('button');
    btn.innerHTML=(s.hot?'<kbd>'+s.hot+'</kbd>':'<span class="empty"></span>')+'<span>'+s.title+'</span><small>'+s.label+'</small>';
    btn.onclick=()=>pick(i);$('places').appendChild(btn);
  }
  for(const [id,u,v,w] of labelViews){
    const b=document.createElement('button');
    b.className='mapSpot';
    const label=String(id).padStart(2,'0')+' '+data.ids[id-1][1];
    b.title=label;b.setAttribute('aria-label',label);
    b.style.left=((u-70)/1040)*100+'%';b.style.top=v/886*100+'%';
    b.style.width=2*w/1040*100+'%';b.style.height=(id===32||id===26?4.8:3.25)+'%';
    b.dataset.label=id;
    b.onclick=e=>{e.stopPropagation();toLabel(id);};$('sheet').append(b);
  }
  $('sheet').onclick=e=>{
    const b=$('plan').getBoundingClientRect(),u=(e.clientX-b.x)/b.width*1040+70,v=(e.clientY-b.y)/b.height*886;
    fromMap(u,v);
  };
  window.addEventListener('resize',updateFov);
  document.addEventListener('pointerlockchange',()=>{
    locked=document.pointerLockElement===canvas;drag=null;
    document.body.classList.toggle('immersed',locked);
    if(locked){hideWelcome();canvas.focus({preventScroll:true});}
    else resetInput();
  });
  document.addEventListener('pointerlockerror',()=>{if(!modal)note('按住鼠标拖动即可转向');});
  document.addEventListener('mousemove',e=>{if(locked&&!modal)lookBy(e.movementX,e.movementY);});
  canvas.addEventListener('pointerdown',e=>{
    if(!state.warmed||locked||modal)return;
    drag={id:e.pointerId,x:e.clientX,y:e.clientY,d:0};
    canvas.setPointerCapture(e.pointerId);canvas.focus({preventScroll:true});
  });
  canvas.addEventListener('pointermove',e=>{
    if(locked||!drag||drag.id!==e.pointerId)return;
    const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
    drag.d+=Math.abs(dx)+Math.abs(dy);
    drag.x=e.clientX;drag.y=e.clientY;
    if(drag.d>3){
      hideWelcome();const factor=e.pointerType==='touch'?2.5:1.7;
      lookBy(dx*factor,dy*factor);
    }
  });
  canvas.addEventListener('pointerup',e=>{
    if(!drag||drag.id!==e.pointerId)return;
    if(drag.d<6&&e.pointerType==='mouse'&&e.button===0){hideWelcome();lock();}
    drag=null;
  });
  canvas.addEventListener('pointercancel',()=>{drag=null;});
  canvas.addEventListener('wheel',e=>{
    if(!modal){e.preventDefault();state.walkFov=clamp(state.walkFov+e.deltaY*.028,32,82);updateFov();}
  },{passive:false});
  const joy=$('padMove');
  function updateJoy(e){
    const r=joy.getBoundingClientRect(),x=e.clientX-r.x-r.width/2,y=e.clientY-r.y-r.height/2;
    const q=1/Math.max(34,Math.hypot(x,y));joystick.x=x*q;joystick.z=-y*q;
    joy.firstElementChild.style.transform='translate('+x*q*34+'px,'+y*q*34+'px)';
  }
  joy.onpointerdown=e=>{joy.setPointerCapture(e.pointerId);hideWelcome();updateJoy(e);};
  joy.onpointermove=e=>{if(joy.hasPointerCapture(e.pointerId))updateJoy(e);};
  joy.onlostpointercapture=()=>{joystick.x=joystick.z=0;joy.firstElementChild.style.transform='none';};
  window.addEventListener('keydown',e=>{
    if(!state.warmed||e.ctrlKey||e.altKey||e.metaKey)return;
    const k=e.code;
    if(modal){
      if(k==='Tab'){
        const els=Array.from($(modal).querySelectorAll('button'));
        const n=els.indexOf(document.activeElement);
        e.preventDefault();els[(n+(e.shiftKey?-1:1)+els.length)%els.length]?.focus();return;
      }
      if(k==='Escape'||k==='KeyM'||k==='Slash'){e.preventDefault();if(!e.repeat)closePanel();return;}
      if(modal!=='atlas'||!/^Digit[0-9]$/.test(k))return;
    }
    if(['Space','Enter'].includes(k)&&e.target instanceof HTMLButtonElement&&e.target!==$('scene'))return;
    if(/^(Key[WASDQE]|Shift(Left|Right)|Space|Arrow(Left|Right|Up|Down))$/.test(k)){
      e.preventDefault();keys.add(k);entry=null;hideWelcome();return;
    }
    if(e.repeat)return;
    if(/^Digit[0-9]$/.test(k))pick((Number(k[5])+9)%10);
    else if(k==='KeyM')openPanel('atlas');
    else if(k==='KeyF')$('fly').click();
    else if(k==='KeyR')pick(0);
    else if(k==='KeyH')hideHud();
    else if(k==='Slash')openPanel('help');
    else if(k==='Escape'){
      if(uiHidden)hideHud();
      release();resetInput();
    }
  });
  window.addEventListener('keyup',e=>keys.delete(e.code));
  window.addEventListener('blur',()=>{resetInput();drag=null;});
  document.addEventListener('visibilitychange',()=>{resetInput();frameBudget=2;});
  canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();note('画面暂时中断，正在恢复',15000);});
  canvas.addEventListener('webglcontextrestored',()=>{lastSun.x=1e4;for(const pool of pools)pool.time=-20;panes.lastTime=-100;frameBudget=4;note('已恢复漫游');});
}
let prior=0,animClock=0;
function animate(t){
  requestAnimationFrame(animate);
  if(document.hidden||modal){prior=t;return;}
  const delta=Math.min(.094,Math.max(0,(t-prior)*.001));
  prior=t;
  const moving=advance(delta);
  if(!moving&&frameBudget<=0&&t-animClock<(prefersStill?1600:44))return;
  animClock=t;
  stage.fog.density=.00292-.0021*clamp((state.h-8)/87,0,1);
  timeUniform.value=prefersStill?0:t*.001;
  setCamera();drawScene();heading();frameBudget=Math.max(frameBudget-1,0);
  stat.ms=delta*1000;
}
async function start(){
  try{
    await makeCampus();setupControls();
    if(settings.quality>0){
      // Warm up both water targets and the glass mirror beneath the loader.
      // The first visible frame and the compass still face the east gate.
      visit(3,true);await task();drawScene();
    }
    loading(92);await task();
    visit(0,true);drawScene();loading(100);
    state.warmed=true;heading();prior=performance.now();
    if(new URLSearchParams(location.search).has('inspect')){
      window.__campus={state,stat,stops,fits,inside,clearSpot,floorAt,move,lookAt,visit,fly,placeViewer,setCamera,drawScene,stage,camera,data,renderer,settings,keys,texMap,matMap,sun,skyFill,markArrival,changeQuality,labelViews,toLabel,fromMap,nearestPlace,pools,layoutPoint,panes};
    }
    document.body.dataset.ready='yes';
    requestAnimationFrame(animate);
    $('loading').style.opacity='0';$('loading').style.pointerEvents='none';
    setTimeout(()=>$('loading').hidden=true,740);
  }catch(err){
    console.error(err);
    $('failure').hidden=false;
    $('failure').textContent='未能加载三维场景。请用本机 Edge 或 Chrome 打开完整的 HTML 文件，并确认已开启硬件加速。 '+String(err.message).slice(0,145);
  }
}
start();
