// Local planar reflections for each courtyard pool. Each camera is the
// mirror of the current eye over that pool, clipped at its own water level.
const pools=[],poolMeshes=[];
const waterCull=new T.Frustum(),waterView=new T.Matrix4();
const clipped=new T.Plane(),corner=new T.Vector4(),nClip=new T.Vector4();
const normalUp=new T.Vector3(0,1,0),shoalScale=new T.Vector3();
function installPool(mat,key){
  const high=key==='圆池水';
  const pool={
    y:high?.396:.197,area:null,mirror:new T.PerspectiveCamera(),target:null,
    matrix:{value:new T.Matrix4()},color:{value:null},opacity:{value:0},
    box:new T.Box3(),time:-10,visible:false,refresh:false,
    lastPos:new T.Vector3(1e4,1e4,1e4),lastRot:new T.Quaternion(),fov:0
  };
  pool.mirror.rotation.order='YXZ';
  pool.mirror.matrixWorldAutoUpdate=true;
  mat.userData.pool=pool;pools.push(pool);
  mat.transparent=true;mat.depthWrite=false;
  mat.forceSinglePass=true;
  mat.roughness=.176;mat.envMapIntensity=.43;
}
function bindPool(mesh,pool){
  mesh.renderOrder=3;
  mesh.castShadow=false;
  mesh.updateMatrixWorld(true);
  pool.box.setFromObject(mesh);
  poolMeshes.push(mesh);
}
function poolShaders(pg,pool){
  const [sx,sy]=layoutPoint('S7',773.31,692.37);
  pg.uniforms.uSplash={value:new T.Vector2(east(sx),south(sy))};
  pg.uniforms.uReflect=pool.color;
  pg.uniforms.uReproject=pool.matrix;
  pg.uniforms.uMirrorStrength=pool.opacity;
  pg.uniforms.uRipple={value:texMap.get('ripple_n.jpg')};
  pg.fragmentShader=[
    'uniform vec2 uSplash;',
    'uniform mat4 uReproject;',
    'uniform sampler2D uReflect;',
    'uniform sampler2D uRipple;',
    'uniform float uMirrorStrength;',
    pg.fragmentShader].join('\n');
  pg.fragmentShader=pg.fragmentShader.replace('#include <normal_fragment_maps>',[
    'float wt=uWind*.132;',
    'vec2 site=vSite.xz;',
    'vec2 rip1=texture2D(uRipple,site*.167+vec2(.158*wt,.221*wt)).rg-.5;',
    'vec2 rip2=texture2D(uRipple,site.yx*.263+vec2(-wt*.14,wt*.252)).gr-.5;',
    'vec2 rip3=texture2D(uRipple,site*.387-vec2(.163*wt,wt*.307)).rg-.5;',
    'vec2 perturb=(rip1+1.134*rip2+.468*rip3);',
    'perturb+=.034*vec2(sin(site.x*4.79+site.y*7.12+wt*5.9),cos(site.y*4.31+site.x*1.67-wt*3.64));',
    'vec2 impact=site-uSplash;',
    'float dSplash=length(impact);',
    'perturb+=.21*impact/max(.62,dSplash)*sin(dSplash*23.6-wt*34.03)*(1.-smoothstep(.27,2.88,dSplash));',
    'vec3 nLake=normalize(vec3(-perturb.x*.289,1.,-perturb.y*.304));',
    'normal=(viewMatrix*vec4(nLake,0.)).xyz;'
  ].join('\n'));
  pg.fragmentShader=pg.fragmentShader.replace('#include <opaque_fragment>',[
    'vec3 vEye=cameraPosition-vSite;',
    'float waterDist=length(vEye);',
    'float facing=clamp(dot(nLake,vEye/max(waterDist,.01)),.003,1.);',
    'float fresnel=clamp(.073+.95*pow(1.-facing,3.62),.03,.962);',
    'vec3 innerLight=outgoingLight;',
    'vec3 gardenMirror=innerLight;',
    'float mirrorMix=0.;',
    'if(uMirrorStrength>.001){',
    '  vec4 mp=uReproject*vec4(vSite,1.);',
    '  vec2 pos=mp.xy/max(mp.w,.0001)*.5+.5;',
    '  vec3 warp=(viewMatrix*vec4(perturb.x,0.,perturb.y,0.)).xyz;',
    '  vec2 delta=vec2(warp.x*.079,warp.z*.042+warp.y*.08);',
    '  pos+=delta*clamp(7.8/waterDist,.27,1.1);',
    '  vec2 border=min(pos,1.-pos);',
    '  mirrorMix=uMirrorStrength*smoothstep(.0,.036,min(border.x,border.y));',
    '  gardenMirror=texture2D(uReflect,clamp(pos,vec2(.002),vec2(.998))).rgb;',
    '}',
    'vec3 bodyLight=innerLight*.471+vec3(.014,.023,.011);',
    'vec3 refl=mix(innerLight*.971,gardenMirror*vec3(.76,.878,.765),mirrorMix);',
    'outgoingLight=mix(bodyLight,refl,fresnel)+min(vec3(.27),max(vec3(0.),innerLight-.28))*.096;',
    'float spray=length(impact*vec2(1.33,.599)+perturb*.83);',
    'float foam=(1.-smoothstep(.19,.862,spray))*(.6+.18*cos(spray*46.-wt*54.+perturb.y*121.));',
    'outgoingLight=mix(outgoingLight,vec3(.574,.654,.649),foam);',
    'diffuseColor.a=min(1.,.569+.425*fresnel+.49*foam);',
    '#include <opaque_fragment>'
  ].join('\n'));
}
function preparePools(){
  if(!pools.length)return false;
  camera.updateMatrixWorld(true);
  waterView.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse);
  waterCull.setFromProjectionMatrix(waterView);
  const q=settings.quality;
  let any=false;
  for(const p of pools){
    p.refresh=false;
    const dist=p.box.distanceToPoint(camera.position);
    p.visible=q>0&&camera.position.y>p.y+.02&&dist<(q===2?74:48)&&waterCull.intersectsBox(p.box);
    if(!p.visible){p.opacity.value=0;continue;}
    p.opacity.value=clamp(((q===2?74:48)-dist)/11,0,1);
    const rank=innerWidth/innerHeight;
    const width=Math.min(Math.floor(innerWidth*renderRatio*(q===2?.8:.53)),q===2?1312:856);
    const height=Math.max(1,Math.round(width/rank));
    const rt=p.target;
    p.refresh=!rt||width!==rt.width||height!==rt.height||camera.position.distanceToSquared(p.lastPos)>.00039||
       1-Math.abs(camera.quaternion.dot(p.lastRot))>.00000017||Math.abs(camera.fov-p.fov)>.006||
       (!prefersStill&&timeUniform.value-p.time>(q===2?.19:.34));
    if(!p.refresh)continue;
    if(!p.target){
      const type=renderer.extensions.has('EXT_color_buffer_float')?T.HalfFloatType:T.UnsignedByteType;
      p.target=new T.WebGLRenderTarget(Math.max(1,width),height,{type,minFilter:T.LinearFilter,magFilter:T.LinearFilter,generateMipmaps:false});
      p.target.texture.name='院落倒影';p.color.value=p.target.texture;
    }else if(width!==rt.width||height!==rt.height)p.target.setSize(Math.max(1,width),height);
    const cam=p.mirror,eye=camera.position;
    cam.fov=camera.fov;cam.aspect=camera.aspect;cam.near=.054;cam.far=357;
    cam.position.set(eye.x,2*p.y-eye.y,eye.z);
    cam.rotation.set(-camera.rotation.x,camera.rotation.y,0,'YXZ');
    cam.updateMatrixWorld(true);cam.updateProjectionMatrix();
    // Treat the surface of the pond as an oblique near plane. Anything under it
    // (bottom, koi or the ground behind the camera) cannot occlude reflections.
    clipped.set(normalUp,-p.y+.0016).applyMatrix4(cam.matrixWorldInverse);
    nClip.set(clipped.normal.x,clipped.normal.y,clipped.normal.z,clipped.constant);
    const e=cam.projectionMatrix.elements;
    corner.set((Math.sign(nClip.x)+e[8])/e[0],(Math.sign(nClip.y)+e[9])/e[5],-1.,(1.+e[10])/e[14]);
    const denom=nClip.dot(corner);
    if(denom<.00001){p.refresh=false;p.opacity.value=0;continue;}
    nClip.multiplyScalar(2./denom);
    e[2]=nClip.x;e[6]=nClip.y;e[10]=nClip.z+1.;e[14]=nClip.w;
    cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
    p.matrix.value.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);
    p.lastPos.copy(camera.position);p.lastRot.copy(camera.quaternion);
    p.time=timeUniform.value;p.fov=camera.fov;
    any=true;
  }
  return any;
}
function drawPools(){
  const prev=renderer.getRenderTarget();
  const visible=poolMeshes.map(m=>m.visible);
  try{
    for(const m of poolMeshes)m.visible=false;
    for(const p of pools){
      if(!p.refresh)continue;
      renderer.setRenderTarget(p.target);
      renderer.render(stage,p.mirror);
      stat.reflections=(stat.reflections||0)+1;
    }
  }finally{
    renderer.setRenderTarget(prev);
    poolMeshes.forEach((m,i)=>m.visible=visible[i]);
  }
}
function fishMotion(item){
  if(prefersStill)return;
  const s=item.site;
  const base=s[4],clock=timeUniform.value;
  const phase=base*7.13+s[1]*.81;
  const u=phase+clock*(.127+.032*Math.sin(phase))+.214*Math.sin(.41*clock+phase);
  const sx=Math.cos(u)*1.059,sy=Math.sin(u)*.617;
  const a=Math.atan2(.617*Math.cos(u),-1.059*Math.sin(u))+base;
  const c=Math.cos(base),v=Math.sin(base);
  item.mat.makeRotationY(-a).scale(shoalScale.set(s[5],s[7],s[6]));
  item.mat.setPosition(s[1]+sx*c-sy*v,s[3]+.0021*Math.sin(2.*u),s[2]+sx*v+sy*c);
}
