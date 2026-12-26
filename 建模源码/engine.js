// Three.js coordinates: metres east, up, south.
const $=id=>document.getElementById(id);
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const task=()=>new Promise(resolve=>setTimeout(resolve,0));
const radians=a=>a*Math.PI/180;
const scale=.478, east=u=>(u-580)*scale, south=v=>(v-490)*scale;
const inverseEast=x=>x/scale+580, inverseSouth=y=>y/scale+490;
const stat={nFrame:0,ms:0,draws:0,tri:0,shadowFrames:0};
const timeUniform={value:0};
const prefersStill=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const bytes=source=>{
  if(Uint8Array.fromBase64)return Uint8Array.fromBase64(source);
  const raw=atob(source),out=new Uint8Array(raw.length);
  for(let i=0;i<out.length;i++)out[i]=raw.charCodeAt(i);
  return out;
};
function readTag(name){
  const e=$(name),text=e.textContent.trim();
  e.remove();return text;
}
const data=JSON.parse(readTag('worldManifest'));
const canopyKeys=new Set(['白槐','海棠','海棠浅','黄杨','柳梢','槐叶','柏','乔木','草丛','疏林','花冠']);
const stage=new T.Scene();
const camera=new T.PerspectiveCamera(57,1,.071,1690);
camera.rotation.order='YXZ';
const sun=new T.DirectionalLight(0xffeed8,3.56);
const skyFill=new T.HemisphereLight(0xf4faff,0xf7e9c6,.568);
const texMap=new Map(),matMap=new Map(),batchList=[],staticMeshes=[];
const vecTemp=new T.Vector3(),mTemp=new T.Matrix4();
const viewRect=new T.Frustum(),viewProj=new T.Matrix4();
let renderer,sky,renderRatio=1,frameBudget=2;
const qualityPresets=[
 {name:'流畅',ratio:.85,map:2048,span:72,plants:.59},
 {name:'均衡',ratio:1,map:4096,span:86,plants:.81},
 {name:'精细',ratio:1.35,map:4096,span:63,plants:1},
];
const settings={quality:2};
const lastSun={x:1e4,z:1e4,high:false,span:0};
function resize(){
  const w=window.innerWidth,h=window.innerHeight;
  camera.aspect=w/h;
  camera.updateProjectionMatrix();
  if(!renderer)return;
  const q=qualityPresets[settings.quality];
  const minScale=state.fly&&settings.quality===2?1.35:1;
  renderRatio=Math.min(q.ratio,Math.max(window.devicePixelRatio||1,minScale),Math.sqrt([1600000,2550000,4000000][settings.quality]/(w*h)));
  renderer.setPixelRatio(renderRatio);
  renderer.setSize(w,h,false);
}
function changeQuality(level){
  settings.quality=level;
  resize();
  const size=qualityPresets[level].map;
  if(sun.shadow.mapSize.width!==size){
    sun.shadow.mapSize.set(size,size);
    if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null;}
  }
  lastSun.x=1e4;frameBudget=3;
}
function initWebGL(){
  renderer=new T.WebGLRenderer({canvas:$('scene'),antialias:true,logarithmicDepthBuffer:true,alpha:false,powerPreference:'high-performance'});
  renderer.outputColorSpace=T.SRGBColorSpace;
  renderer.toneMapping=T.ACESFilmicToneMapping;
  renderer.toneMappingExposure=.98;
  renderer.shadowMap.enabled=true;
  renderer.shadowMap.type=T.PCFShadowMap;
  renderer.shadowMap.autoUpdate=false;
  sun.castShadow=true;
  sun.shadow.camera.near=1;
  sun.shadow.camera.far=690;
  sun.shadow.bias=-.000028;
  sun.shadow.normalBias=.029;
  sun.shadow.radius=1.45;
  sun.shadow.intensity=.94;
  stage.add(sun,sun.target,skyFill);
  stage.fog=new T.FogExp2(0xcdd8dc,.00294);
  stage.background=new T.Color(0xbdd3ea);
  resize();changeQuality(innerWidth<840?0:2);
  window.addEventListener('resize',()=>{resize();frameBudget=3;});
}
function drawShadows(){
  const c=camera.position,high=c.y>26;
  const s=qualityPresets[settings.quality];
  const radius=high?284:s.span;
  if(Math.hypot(c.x-lastSun.x,c.z-lastSun.z)<(high?70:20)&&lastSun.high===high)return false;
  lastSun.x=c.x;lastSun.z=c.z;lastSun.high=high;lastSun.span=radius;
  const center=high?new T.Vector3(6,4,-8):new T.Vector3(c.x,4,c.z);
  sun.target.position.copy(center);
  sun.position.copy(center).addScaledVector(new T.Vector3(.556,.741,.377),347);
  // The low preset covers over twice as much ground per texel. Scale
  // the receiver offset with that distance, including portrait viewports.
  const texel=2*radius/s.map;
  sun.shadow.normalBias=Math.max(.026,texel*(high?.84:.91));
  sun.shadow.bias=-Math.min(.00012,texel*.00092);
  sun.shadow.radius=high?.92:1.37;
  Object.assign(sun.shadow.camera,{left:-radius,right:radius,top:radius,bottom:-radius});
  sun.shadow.camera.updateProjectionMatrix();
  renderer.shadowMap.needsUpdate=true;
  stat.shadowFrames++;
  return true;
}
function readSky(binary){
  const hdr=new HDRLoader().parse(binary.buffer);
  const p=hdr.data,cut=T.DataUtils.toHalfFloat(5.28);
  for(let i=0;i<p.length;i+=4){
    p[i]=Math.min(p[i],cut);p[i+1]=Math.min(p[i+1],cut);p[i+2]=Math.min(p[i+2],cut);
  }
  sky=new T.DataTexture(p,hdr.width,hdr.height,T.RGBAFormat,hdr.type);
  sky.colorSpace=T.LinearSRGBColorSpace;
  sky.minFilter=T.LinearFilter;sky.magFilter=T.LinearFilter;
  sky.generateMipmaps=false;sky.flipY=true;sky.needsUpdate=true;
  sky.mapping=T.EquirectangularReflectionMapping;
  stage.background=sky;stage.environment=sky;
  stage.backgroundIntensity=.84;stage.environmentIntensity=.69;
}
async function decodeAssets(){
  const files=JSON.parse(readTag('textures'));
  const names=Object.keys(files);
  let n=0;
  const loader=new T.TextureLoader();
  async function load(k) {
    const bin=bytes(files[k]);delete files[k];
    if(k==='sky.hdr'){readSky(bin);return;}
    const url=URL.createObjectURL(new Blob([bin],{type:k.endsWith('.png')?'image/png':'image/jpeg'}));
    try{
      const t=await loader.loadAsync(url);
      const linear=k.endsWith('_n.jpg')||k==='groundao.png';
      t.name=k;t.colorSpace=linear?T.NoColorSpace:T.SRGBColorSpace;
      if(k!=='groundao.png'&&!/^text\d/.test(k))t.wrapS=t.wrapT=T.RepeatWrapping;
      t.anisotropy=Math.min(k.endsWith('.png')?5:8,renderer.capabilities.getMaxAnisotropy());
      texMap.set(k,t);
    }finally{URL.revokeObjectURL(url);}
  }
  for(let i=0;i<names.length;i+=10){
    await Promise.all(names.slice(i,i+10).map(load));
    n+=10;loading(13+Math.min(1,n/names.length)*43);
  }
}
function makeMaterial(key){
  if(matMap.has(key))return matMap.get(key);
  const d=data.mat[key],kind=d.k,leaf=kind==='leaf',water=kind==='water',glass=kind==='glass';
  const map=texMap.get(d.tex)||null;
  const base={
    color:'#'+d.rgb,vertexColors:true,map,roughness:d.r,metalness:d.m,
    alphaTest:d.a||0,side:T.DoubleSide,shadowSide:T.DoubleSide
  };
  const m=new T.MeshStandardMaterial(base);
  m.name=key;
  if(d.n){
    const normal=texMap.get(d.tex.replace('.jpg','_n.jpg'));
    if(normal){m.normalMap=normal;m.normalScale.setScalar(d.n);}
  }
  if(glass){m.envMapIntensity=1.22;m.roughness=.21;}
  if(leaf){
    m.envMapIntensity=.62;m.roughness=1.0;
    if(renderer.getContext().getContextAttributes()?.antialias){
      m.alphaToCoverage=true;m.alphaTest*=.855;
    }
  }
  if(kind==='net'){
    // Preserve fractional coverage between the fine strands at distance.
    m.transparent=true;m.depthWrite=false;m.alphaTest=.012;
    m.forceSinglePass=true;
  }
  if(kind==='bloom'){m.envMapIntensity=.84;m.roughness=.924;}
  if(kind==='board'||kind==='spray'){
    m.transparent=true;m.opacity=kind==='board'?.41:({'薄水帘':.136,'涧流':.313,'迸溅':.872}[key]||.554);m.depthWrite=false;
    if(kind==='spray'){m.envMapIntensity=1.067;m.forceSinglePass=true;}
  }
  if(water)installPool(m,key);
  if(kind==='ripple'){m.transparent=true;m.opacity=.164;m.depthWrite=false;}
  if(kind==='koi'){m.roughness=.69;m.envMapIntensity=.516;}
  const ao=texMap.get('groundao.png');
  const moving=leaf&&!prefersStill;
  const useAo=!!ao&&!['glass','water','board','sign'].includes(kind)&&(!leaf||key==='草丛'||key==='黄杨');
  const options=[leaf,water,glass,moving,useAo,kind==='sign',kind==='bloom',kind==='koi',kind==='spray'].map(Number).join('');
  m.customProgramCacheKey=()=>kind==='spray'?options+'-'+key:options;
  m.onBeforeCompile=program=>{
    program.uniforms.uWind=timeUniform;
    program.uniforms.groundShadow={value:ao};
    program.vertexShader='varying vec3 vSite;\nuniform float uWind;\n'+program.vertexShader;
    program.fragmentShader='varying vec3 vSite;\nuniform sampler2D groundShadow;\nuniform float uWind;\n'+program.fragmentShader;
    program.vertexShader=program.vertexShader.replace('#include <project_vertex>',[
      'vec4 pointSite = vec4(transformed,1.);',
      '#ifdef USE_INSTANCING',
      'pointSite=instanceMatrix*pointSite;',
      '#endif',
      'vSite=(modelMatrix*pointSite).xyz;',
      moving?'float phase = dot(vSite.xz,vec2(.21,.36)) + uWind*.88; transformed.x+=(sin(phase*1.44)+sin(phase+vSite.y*.67)*.7)*uv.y*min(.028, .006*vSite.y);':'',
      '#include <project_vertex>'
    ].join('\n'));
    if(kind==='koi'&&!prefersStill){
      program.vertexShader=program.vertexShader.replace('#include <begin_vertex>',[
        '#include <begin_vertex>',
        'float swim=instanceMatrix[3].z*.61+uWind*6.5+position.x*15.4;',
        'transformed.z+=(.007+.061*pow(max(0.,-position.x*4.1),2.))*sin(swim);'
      ].join('\n'));
    }
    if(kind==='spray') {
      // Droplet seed and launch speed are shared by all corners of a drop.
      // The parabola is relative to its own impact on one of the three levels.
      if(key==='迸溅'){
        program.vertexShader=program.vertexShader.replace('#include <begin_vertex>',[
          '#include <begin_vertex>',
          'float life=2.*uv.y/9.81;',
          'float age=fract(uv.x+uWind/life);',
          'float born=fract(uv.x);',
          'float az=floor(uv.x)*.175-2.8;',
          'transformed.y += (2.*uv.y*uv.y/9.81)*(age*(1.-age)-born*(1.-born));',
          'transformed.xz += vec2(cos(az),sin(az))*.821*life*(age-born);'
        ].join('\n'));
      }
      program.fragmentShader=program.fragmentShader.replace('#include <opaque_fragment>',[
        'float fHeight=clamp((vSite.y>2.344?3.415:(vSite.y>1.257?2.357:1.271))-vSite.y,0.,3.2);',
        'float fall=sqrt(fHeight*.20387+.0029);',
        'float rivulet=sin(156.*vSite.z+44.*vSite.x+27.*fall);',
        'float wave=sin((fall-uWind)*55.+rivulet*1.7)*.47+sin(97.*(fall-uWind)-73.*vSite.z)*.39;',
        'float glint=smoothstep(.432,.835,wave);',
        key==='迸溅'?'outgoingLight+=vec3(.71,.811,.882)*(.61+.84*glint);':
        key==='薄水帘'?'diffuseColor.a*=.621+.224*wave+.67*glint;outgoingLight+=vec3(.102,.138,.158)*(.43+glint);':
        key==='涧流'?'diffuseColor.a*=.742+.243*wave+.41*glint;outgoingLight+=vec3(.177,.197,.231)*(.34+1.8*glint);':
          'diffuseColor.a*=.88+.175*wave;outgoingLight+=vec3(.126,.166,.179)*(.978+.62*glint);',
        '#include <opaque_fragment>'
      ].join('\n'));
    }
    if(leaf||kind==='bloom') {
      program.fragmentShader=program.fragmentShader.replace('#include <normal_fragment_maps>',[
        '#include <normal_fragment_maps>',
        'vec3 leafUp=(viewMatrix*vec4(.12,1.0,-.04,0.)).xyz;',
        leaf?'normal=normalize(normal*.39+leafUp*.87);':'normal=normalize(normal*.71+leafUp*.47);'
      ].join('\n'));
      program.fragmentShader=program.fragmentShader.replace('#include <opaque_fragment>',[
        leaf?'outgoingLight+=diffuseColor.rgb*vec3(.102,.121,.062);':'outgoingLight+=diffuseColor.rgb*vec3(.164,.161,.121);',
        '#include <opaque_fragment>'
      ].join('\n'));
    }
    if(useAo){
      program.fragmentShader=program.fragmentShader.replace('#include <opaque_fragment>',[
        'vec2 auv=vec2(vSite.x/480.+.5,.5-vSite.z/400.);',
        'float groundOcclusion=texture2D(groundShadow,auv).r;',
        'float proximity=(1.-smoothstep(.03,1.55,vSite.y))*smoothstep(-.25,.01,vSite.y);',
        'outgoingLight*=mix(1.,max(.30,groundOcclusion),proximity*.9);',
        '#include <opaque_fragment>'
      ].join('\n'));
    }
    if(water)poolShaders(program,m.userData.pool);
    if(glass)glassProgram(program);
  };
  matMap.set(key,m);
  return m;
}
function seamNormals(g){
  // Duplicate corner positions are kept for UVs and colours. Average their
  // normals after triangulation to keep the curvature of petals and twigs.
  const pts=g.attributes.position.array,nrm=g.attributes.normal.array;
  const buckets=new Map(),ids=new Uint32Array(pts.length/3);
  const value=new Float32Array(pts.length);
  for(let n=0,i=0;i<pts.length;n++,i+=3){
    const tag=Math.round(pts[i]*1e5)+','+Math.round(pts[i+1]*1e5)+','+Math.round(pts[i+2]*1e5);
    let index=buckets.get(tag);
    if(index===undefined){index=buckets.size*3;buckets.set(tag,index);}
    value[index]+=nrm[i];value[index+1]+=nrm[i+1];value[index+2]+=nrm[i+2];
    ids[n]=index;
  }
  for(let i=0;i<buckets.size*3;i+=3){
    const l=Math.hypot(value[i],value[i+1],value[i+2]);
    if(l<1e-6)continue;
    value[i]/=l;value[i+1]/=l;value[i+2]/=l;
  }
  for(let i=0,n=0;i<pts.length;i+=3,n++){
    const k=ids[n];
    if(nrm[i]*value[k]+nrm[i+1]*value[k+1]+nrm[i+2]*value[k+2]>.18){
      nrm[i]=value[k];nrm[i+1]=value[k+1];nrm[i+2]=value[k+2];
    }
  }
}
function decodeGeometry(bin,off,n,key){
  const source=new Float32Array(bin,off,n*6),octet=new Uint8Array(bin,off,n*24);
  const positions=new Float32Array(n*3),uv=new Float32Array(n*2),cols=new Uint8Array(n*3);
  const idx=n>65534?new Uint32Array(n*2):new Uint16Array(n*2);
  let count=0;
  const lut=Array.from({length:256},(_,i)=>Math.round(255*(i/255)**2.2));
  for(let i=0,j=0,v=0,k=0,l=0;i<n;i++,j+=6,v+=3,k+=2,l+=24){
    positions[v]=source[j];positions[v+1]=source[j+2];positions[v+2]=source[j+1];
    uv[k]=source[j+3];uv[k+1]=source[j+4];
    cols[v]=lut[octet[l+20]];cols[v+1]=lut[octet[l+21]];cols[v+2]=lut[octet[l+22]];
    const f=octet[l+23];if(f<3)continue;
    idx[count++]=i;idx[count++]=i+1;idx[count++]=i+2;
    if(f===4){idx[count++]=i;idx[count++]=i+2;idx[count++]=i+3;}
  }
  const g=new T.BufferGeometry();
  g.setAttribute('position',new T.BufferAttribute(positions,3));
  g.setAttribute('uv',new T.BufferAttribute(uv,2));
  g.setAttribute('color',new T.BufferAttribute(cols,3,true));
  g.setIndex(new T.BufferAttribute(idx.subarray(0,count),1));
  g.computeVertexNormals();g.computeBoundingSphere();
  g.name=key;return g;
}
function matrixFrom(s){
  const m=new T.Matrix4().makeRotationY(-s[4]);
  m.scale(new T.Vector3(s[5],s[7],s[6]));
  m.setPosition(s[1],s[3],s[2]);return m;
}
// Small detail only needs to survive while it is larger than a pixel.
// Trunks, broad foliage, flower sprays and buildings keep their silhouettes.
const rangeLimit={
  streetmetal:86, fitting:165, bank:39, grass:44, bush:121, petals:31, far:433, tree:348,
  hero:317, shadebranch:159, city:1170, street:532, flowering:36, koi:54, bud:19, bough:46, drift:21
};
const stamens=new Set(['花蕊','花心','嫩萼','蓓蕾','细枝']);
const blooms=new Set(['槐苞','槐萼','花瓣内','花瓣外','苞萼','槐蕊','白蕊','槐瓣']);
function partRange(key,detail,material){
  if(detail==='shadebranch'&&(material==='白蕊'||material==='槐瓣'||material==='嫩萼'))return 1;
  if(stamens.has(material)&&detail!=='flowering')return 0;
  if(detail==='bud'&&(material==='海棠 · 花药'||material==='海棠 · 雄蕊'||material==='海棠 · 栗芽'))return 0;
  if(blooms.has(material))return 1;
  if(material==='树梢'&&['hero','tree'].includes(detail))return 2;
  if(detail==='fitting'&&material==='支架')return 2;
  if(key.startsWith('小桥')&&material==='雕花')return 2;
  if(key.startsWith('花窗'))return 2;
  return 3;
}
const petalAngles=new T.Euler(0,0,0,'YXZ'),petalScale=new T.Vector3();
function fallingPetal(item){
  const m=item.mat,s=item.site,phi=s[4],t=timeUniform.value;
  const period=5.56+1.38*Math.sin(phi*11.73);
  const top=3.07+.52*Math.cos(9.*phi);
  const initial=clamp(1.-(s[3]-.118)/top,0.,.989);
  const a=(initial+t/period)%1.;
  const hit=clamp(Math.min(a*8.687,(1.-a)*11.5),0.,1.);
  const u=a*period;
  const phase=3.1*u+phi;
  const tilt=phi+.81*Math.cos(phase*1.768);
  const x=s[1]+.216*u+.284*Math.cos(phase*.78)+.11*Math.sin(phi*16.);
  const z=s[2]-.105*u+.177*Math.sin(phase*.91);
  const y=.144+top*(1.-a)-.027*Math.sin(phase*2.);
  petalAngles.set(tilt,phi+u*.85+.82*Math.sin(phase*.925),u*2.3+phi);
  m.makeRotationFromEuler(petalAngles).scale(petalScale.setScalar(Math.max(.0001,s[5]*hit)));
  m.setPosition(x,y,z);
}
function initGeometry(raw){
  const sites={};
  for(const s of data.sites) (sites[s[0]]??=[]).push(s);
  for(const [key,rec] of Object.entries(data.meshes)){
    const all=sites[key];if(!all?.length)continue;
    const tree=['hero','far','tree'].includes(rec.detail);
    const isBatch=all.length>1,parts=[];
    let pack;
    if(isBatch){
      const base=tree?9.8:rec.detail==='shadebranch'?8.6:rec.detail==='grass'?.71:rec.detail==='city'?59:rec.detail==='street'?8.25:
        rec.detail==='bud'?.48:rec.detail==='koi'?1.91:rec.detail==='bush'?1.67:5.21;
      const items=all.map(s=>({
        site:s,mat:matrixFrom(s),color:new T.Color((s[8]/255)**2.2,(s[9]/255)**2.2,(s[10]/255)**2.2),
        sphere:new T.Sphere(new T.Vector3(s[1],s[3]+(tree||rec.detail==='street'?4.5:rec.detail==='city'?23:0)*s[7],s[2]),base*Math.max(...s.slice(5,8)))
      }));
      const groups=[[],[],[],[]];
      const colorBuffer=new T.InstancedBufferAttribute(new Float32Array(all.length*3),3);
      colorBuffer.setUsage(T.DynamicDrawUsage);
      pack={items,parts,detail:rec.detail,key,groups,prev:[],colorBuffer,
        max:rangeLimit[rec.detail]||255,animated:!prefersStill&&(rec.detail==='koi'||rec.detail==='drift')};
      batchList.push(pack);
    }
    for(const [mk,[offset,n]] of Object.entries(rec.b)){
      const g=decodeGeometry(raw,offset,n,key);
      if(data.mat[mk].smooth)seamNormals(g);
      const m=makeMaterial(mk);
      const obj=isBatch?new T.InstancedMesh(g,m,all.length):new T.Mesh(g,m);
      obj.name=key+' / '+mk;
      obj.receiveShadow=true;
      obj.castShadow=!!rec.shadow&&!['paint','net'].includes(data.mat[mk].k)&&!['绳白','水','倒影','鱼'].includes(mk);
      if(isBatch){
        obj.frustumCulled=false;
        if(parts.length)obj.instanceMatrix=parts[0].instanceMatrix;
        else obj.instanceMatrix.setUsage(T.DynamicDrawUsage);
        obj.instanceColor=pack.colorBuffer;
        obj.userData.band=partRange(key,rec.detail,mk);
        parts.push(obj);
      } else {
        obj.matrix.copy(matrixFrom(all[0]));obj.matrixAutoUpdate=false;
        staticMeshes.push(obj);
        if(data.mat[mk].k==='glass')registerGlass(obj);
      }
      if(data.mat[mk].k==='leaf')obj.renderOrder=1;
      if(data.mat[mk].k==='water')bindPool(obj,m.userData.pool);
      if(['ripple','spray'].includes(data.mat[mk].k))obj.renderOrder=4;
      stage.add(obj);
    }
  }
}
function updateBatches(recast,mirror=false){
  const c=camera.position;
  const q=qualityPresets[settings.quality],aerial=c.y>25;
  camera.updateMatrixWorld(true);
  viewProj.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse);
  viewRect.setFromProjectionMatrix(viewProj);
  const detailScale=q.plants*clamp(56/camera.fov,.857,1.59);
  const small=(10.5*detailScale)**2,flowers=(29*detailScale)**2,twigs=(94*detailScale)**2;
  const shadowCut=(lastSun.span*1.85)**2;
  const reflectCut=71*71;
  for(const {items,parts,detail,groups,prev,max,animated} of batchList){
    const cutoff=(aerial&&max>80)?Math.max(max,790):max*(max>300?1:detailScale);
    const stop=cutoff*cutoff;
    for(const a of groups)a.length=0;
    for(const item of items){
      const d=item.sphere.center.distanceToSquared(c);
      if(d>stop)continue;
      if(!(recast&&d<shadowCut)&&!(mirror&&d<reflectCut)&&!viewRect.intersectsSphere(item.sphere)){
        if(!panes.refresh||max<63||d>14400||!panes.frustum.intersectsSphere(item.sphere))continue;
      }
      if(animated){
        if(detail==='drift')fallingPetal(item);
        else fishMotion(item);
      }
      groups[d<small?0:d<flowers?1:d<twigs?2:3].push(item);
    }
    // The materials of the same tree share transform and colour arrays.
    // The lists are near-first; a shorter prefix suffices for small elements.
    let n=0,dirty=false;
    const first=parts[0];
    for(let k=0;k<4;k++){
      for(const item of groups[k]){
        if(prev[n]!==item){
          first.setColorAt(n,item.color);first.setMatrixAt(n,item.mat);
          prev[n]=item;dirty=true;
        }else if(animated)first.setMatrixAt(n,item.mat);
        n++;
      }
      for(const obj of parts){
        if(obj.userData.band===k){obj.visible=n>0;obj.count=n;}
      }
    }
    if(n){
      if(animated||dirty)first.instanceMatrix.needsUpdate=true;
      if(dirty)first.instanceColor.needsUpdate=true;
    }
  }
}
async function makeCampus(){
  initWebGL();loading(7);await task();
  const raw=bytes(readTag('geometry'));
  const inflate=new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer();
  loading(15);
  await decodeAssets();await task();
  const binary=await inflate;
  initGeometry(binary);
  loading(68);await task();
  // The default framebuffer and the linear reflection targets do not share
  // the same program. Prepare both before the first walk to the two pools.
  const stillUsing=renderer.getRenderTarget();
  const scratch=settings.quality?new T.WebGLRenderTarget(1,1):null;
  const ready=[];
  if(scratch){
    try{
      renderer.setRenderTarget(scratch);
      ready.push(renderer.compileAsync(stage,camera));
    }finally{
      renderer.setRenderTarget(stillUsing);
      scratch.dispose();
    }
  }
  ready.push(renderer.compileAsync(stage,camera));
  for(const t of texMap.values())renderer.initTexture(t);
  loading(78);await task();
  await Promise.all(ready);
  loading(85);await task();
}
function drawScene(){
  const recast=drawShadows();
  const mirrors=preparePools();
  const windows=prepareGlass();
  updateBatches(recast,mirrors);
  if(mirrors)drawPools();
  if(windows)drawGlass();
  renderer.render(stage,camera);
  stat.draws=renderer.info.render.calls;
  stat.tri=renderer.info.render.triangles;
  stat.nFrame++;
}
