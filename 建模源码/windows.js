// A single local reflection follows the glazed facade in front of the eye.
// Adjacent coplanar windows share a camera, including shallow recesses.
// Geometry, rather than a separate coordinate list, defines each wall.
const panes={
  faces:[],active:null,mirror:new T.PerspectiveCamera(),target:null,
  texture:{value:null},projection:{value:new T.Matrix4()},plane:{value:new T.Vector4()},
  weight:{value:0},power:1,frustum:new T.Frustum(),look:new T.Vector3(),
  lastPos:new T.Vector3(),lastQ:new T.Quaternion(),lastTime:-100,fov:0,
  nFrames:0,refresh:false
};
function registerGlass(obj){
  const {position,normal}=obj.geometry.attributes;
  const a=new T.Vector3(),b=new T.Vector3(),d=new T.Vector3(),n=new T.Vector3();
  const local=[];
  // A window in this kit is a rectangular four-corner face. Ignore the
  // panes on curved domes and the tiny glass covers on display boards.
  if(position.count%4)return;
  for(let i=0;i<position.count;i+=4){
    n.fromBufferAttribute(normal,i).transformDirection(obj.matrix);
    if(Math.abs(n.y)>.002)continue;
    a.fromBufferAttribute(position,i).applyMatrix4(obj.matrix);
    b.fromBufferAttribute(position,i+1).applyMatrix4(obj.matrix);
    d.fromBufferAttribute(position,i+3).applyMatrix4(obj.matrix);
    const area=a.distanceTo(b)*a.distanceTo(d);
    if(area<.728)continue;
    const distance=a.dot(n);
    let group=local.find(p=>p.normal.dot(n)>.99995&&Math.abs(p.z-distance)<.752);
    if(!group){
      group={normal:n.clone(),z:distance,front:distance,
        apertures:[],key:obj.name.split(' / ')[0],box:new T.Box3()};
      local.push(group);panes.faces.push(group);
    }
    group.front=Math.max(group.front,distance);
    const c=b.clone().lerp(d,.5);
    const sphere=new T.Sphere(c,a.distanceTo(c)+.045);
    group.apertures.push({c,sphere,area});
    group.box.expandByPoint(a).expandByPoint(b).expandByPoint(d).expandByPoint(b.clone().add(d).sub(a));
  }
}
function glassProgram(shader){
  shader.uniforms.uGlassTex=panes.texture;
  shader.uniforms.uGlassVP=panes.projection;
  shader.uniforms.uGlassPlane=panes.plane;
  shader.uniforms.uGlassFade=panes.weight;
  shader.fragmentShader=[
    'uniform sampler2D uGlassTex;',
    'uniform mat4 uGlassVP;',
    'uniform vec4 uGlassPlane;',
    'uniform float uGlassFade;',shader.fragmentShader].join('\n');
  shader.fragmentShader=shader.fragmentShader.replace('#include <opaque_fragment>',[
    'vec3 eyeDir=normalize(cameraPosition-vSite);',
    'vec3 glassNormal=inverseTransformDirection(normal,viewMatrix);',
    'float match=abs(dot(vec4(vSite,1.),uGlassPlane));',
    'float vFacing=clamp(dot(eyeDir,glassNormal),.01,1.);',
    'float full=uGlassFade*(1.-smoothstep(.703,1.18,match))*smoothstep(.987,.9985,dot(glassNormal,uGlassPlane.xyz));',
    'if(full>.001){',
    ' vec4 coord=uGlassVP*vec4(vSite,1.);',
    ' vec2 uvGlass=.5+.5*coord.xy/max(.001,coord.w);',
    ' vec2 edge=min(uvGlass,1.-uvGlass);',
    ' full*=smoothstep(.0,.043,min(edge.x,edge.y));',
    ' vec3 image=texture2D(uGlassTex,clamp(uvGlass,vec2(.002),vec2(.998))).rgb;',
    ' vec3 filterTint=vec3(.825,.904,.941);',
    ' float F=.105+.58*pow(1.-vFacing,4.25);',
    ' vec3 room=outgoingLight*.677+vec3(.0055,.0059,.0058);',
    ' vec3 reflective=mix(room,image*filterTint,F);',
    ' outgoingLight=mix(outgoingLight,reflective,full);',
    '}',
    '#include <opaque_fragment>'
  ].join('\n'));
}
const paneBuffer=new T.Vector3(),paneEye=new T.Vector3();
function dominantGlass(){
  const eye=camera.position;
  camera.updateMatrixWorld(true);
  camera.getWorldDirection(panes.look);
  viewProj.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse);
  viewRect.setFromProjectionMatrix(viewProj);
  let best=.019,winner=null;
  for(const f of panes.faces){
    const depth=f.normal.dot(eye)-f.z;
    if(depth<.156||depth>39||panes.look.dot(f.normal)>.25||!viewRect.intersectsBox(f.box))continue;
    let score=0;
    for(const p of f.apertures){
      if(!viewRect.intersectsSphere(p.sphere))continue;
      const z=paneBuffer.subVectors(p.c,eye).dot(panes.look);
      if(z<-1.2)continue;
      const d2=paneBuffer.lengthSq()+.67;
      const importance=Math.min(1,depth/Math.sqrt(d2));
      score+=Math.min(.86,p.area/d2)*importance*clamp(z*z/d2,.08,1.);
    }
    if(f===panes.active)score*=1.22;
    if(score>best){best=score;winner=f;}
  }
  return winner;
}
function prepareGlass(){
  const p=panes;
  p.refresh=false;p.weight.value=0;
  // Lower presets keep the global environment so an older GPU only does
  // the main pass while traversing the classroom courts.
  if(!p.power||settings.quality<2||camera.position.y>24)return false;
  const wall=dominantGlass();
  if(!wall)return false;
  const n=wall.normal,eye=camera.position;
  const dist=n.dot(eye)-wall.z;
  const w=Math.min(1056,Math.ceil(innerWidth*renderRatio*.651));
  const h=Math.max(1,Math.ceil(w/camera.aspect));
  const stale=wall!==p.active||!p.target||p.target.width!==w||p.target.height!==h||
    eye.distanceToSquared(p.lastPos)>.0019||1-Math.abs(camera.quaternion.dot(p.lastQ))>.000003||
    Math.abs(camera.fov-p.fov)>.135||(!prefersStill&&timeUniform.value-p.lastTime>.31);
  p.weight.value=p.power*clamp((39.-dist)/12.,0,1);
  if(!stale)return false;
  if(!p.target){
    const type=renderer.extensions.has('EXT_color_buffer_float')?T.HalfFloatType:T.UnsignedByteType;
    p.target=new T.WebGLRenderTarget(w,h,{type,minFilter:T.LinearFilter,magFilter:T.LinearFilter,generateMipmaps:false});
    p.target.texture.name='南北庭院 · 窗中倒影';
  }else if(p.target.width!==w||p.target.height!==h)p.target.setSize(w,h);
  const mirror=p.mirror;
  mirror.fov=Math.min(91,camera.fov*1.066);
  mirror.aspect=camera.aspect;
  mirror.near=.047;mirror.far=358;
  mirror.position.copy(eye).addScaledVector(n,-2*dist);
  mirror.up.set(0,1,0).applyQuaternion(camera.quaternion).reflect(n);
  mirror.lookAt(paneEye.copy(p.look).reflect(n).add(mirror.position));
  mirror.updateProjectionMatrix();mirror.updateMatrixWorld(true);
  // Clip the facade immediately in front of the virtual eye so that neither
  // the wall nor another pane on it can appear in its own reflection.
  clipped.set(n,-wall.front-.156).applyMatrix4(mirror.matrixWorldInverse);
  nClip.set(clipped.normal.x,clipped.normal.y,clipped.normal.z,clipped.constant);
  const e=mirror.projectionMatrix.elements;
  corner.set((Math.sign(nClip.x)+e[8])/e[0],(Math.sign(nClip.y)+e[9])/e[5],-1.,(1.+e[10])/e[14]);
  const denom=nClip.dot(corner);
  if(denom<.001){p.weight.value=0;return false;}
  nClip.multiplyScalar(2./denom);
  e[2]=nClip.x;e[6]=nClip.y;e[10]=nClip.z+1.;e[14]=nClip.w;
  mirror.projectionMatrixInverse.copy(mirror.projectionMatrix).invert();
  p.projection.value.multiplyMatrices(mirror.projectionMatrix,mirror.matrixWorldInverse);
  p.frustum.setFromProjectionMatrix(p.projection.value);
  p.plane.value.set(n.x,n.y,n.z,-wall.z);
  p.active=wall;
  p.lastQ.copy(camera.quaternion);p.lastPos.copy(eye);
  p.lastTime=timeUniform.value;p.fov=camera.fov;p.refresh=true;
  return true;
}
function drawGlass(){
  const p=panes;
  const prev=renderer.getRenderTarget(),weight=p.weight.value;
  const opacity=pools.map(o=>o.opacity.value);
  try{
    p.weight.value=0;p.texture.value=null;
    for(const o of pools)o.opacity.value=0;
    renderer.setRenderTarget(p.target);
    renderer.render(stage,p.mirror);
    p.nFrames++;
  }finally{
    renderer.setRenderTarget(prev);
    p.weight.value=weight;p.texture.value=p.target.texture;
    for(const [i,o] of pools.entries())o.opacity.value=opacity[i];
  }
}
