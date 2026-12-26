"""Run with Blender in background. The model is built in a fresh scene only."""
import bpy, sys, json, math, os, time
import numpy as np
from mathutils import Vector
from pathlib import Path
from math import sin,cos,pi,radians
BASE=Path(__file__).resolve().parent
BUILD=Path(os.environ.get("CAMPUS_BUILD",BASE/"build")).resolve()
TEX=BUILD/'tex'
options=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if not bpy.app.background:
    raise RuntimeError('This build script is for a clean background session.')
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.name='天津市咸水沽第一中学 · 海棠花开'
scene.unit_settings.system='METRIC'
scene.unit_settings.scale_length=1.0
scene.render.fps=30
def tr(x,y,h):return ((x-580)*.478,(490-y)*.478,h)
def rgb(h):
    def c(v):return (v/255/12.92) if v<=10 else ((v/255+.055)/1.055)**2.4
    return tuple(c(int(h[i:i+2],16)) for i in range(0,6,2))+(1.,)
data=json.loads((BUILD/'campus.json').read_text(encoding='utf8'))
geom=(BUILD/'campus.bin').read_bytes()
layers={};mats={};assets={}
def get_layer(key):
    if key not in layers:
        col=bpy.data.collections.new(key)
        scene.collection.children.link(col)
        layers[key]=col
    return layers[key]
controls=get_layer('00 位置校正 · 按编号移动')
parent_of={}
for code,rec in data['layout'].items():
    pivot=tr(*rec['pivot'],0)
    east,north,degrees=rec['delta']
    root=bpy.data.objects.new(code+' · '+rec['name'],None)
    controls.objects.link(root)
    root.empty_display_type='CIRCLE'
    root.empty_display_size=1.8
    root.show_in_front=True
    root.location=(pivot[0]+east,pivot[1]+north,0)
    root.rotation_euler.z=-radians(degrees)
    root.lock_scale=(True,True,True)
    root.lock_rotation=(True,True,False)
    root.lock_location=(False,False,True)
    root['校正编号']=code
    root['原点东米']=pivot[0]
    root['原点北米']=pivot[1]
    root['关联部件']=len(rec['sites'])
    for index in rec['sites']:
        if index in parent_of:raise ValueError('Duplicate owner')
        parent_of[index]=root
for key in sorted({v['layer'] for v in data['meshes'].values()}):
    get_layer(key)
cam_layer=get_layer('10 光照与镜头')
def add_node(nt,k,x,y):
    n=nt.nodes.new(k)
    n.location=(x,y)
    return n
def product(nt,a,b,x,y):
    mix=add_node(nt,'ShaderNodeMixRGB',x,y)
    mix.blend_type='MULTIPLY'
    mix.inputs[0].default_value=1.
    nt.links.new(a,mix.inputs[1])
    if isinstance(b,tuple):mix.inputs[2].default_value=b
    else:nt.links.new(b,mix.inputs[2])
    return mix.outputs[0]
def picture(nt,name,x,y,linear=False):
    im=bpy.data.images.load(str(TEX/name),check_existing=True)
    if linear:im.colorspace_settings.name='Non-Color'
    tex=add_node(nt,'ShaderNodeTexImage',x,y)
    tex.image=im
    tex.interpolation='Linear'
    return tex
def sky_distance():
    # Aerial perspective without a campus-sized scatter volume. Camera rays near
    # the horizon gather blue-grey sky light; direct sun and GI stay unchanged.
    tree=bpy.data.node_groups.new('薄霭 · 视距与仰角','ShaderNodeTree')
    tree.interface.new_socket(name='表面',in_out='INPUT',socket_type='NodeSocketShader')
    tree.interface.new_socket(name='表面',in_out='OUTPUT',socket_type='NodeSocketShader')
    get=lambda t,x,y:add_node(tree,t,x,y)
    wire=tree.links.new
    eye=get('ShaderNodeCameraData',-1130,275)
    light=get('ShaderNodeLightPath',-391,504)
    incoming=get('ShaderNodeNewGeometry',-1296,-76)
    vertical=get('ShaderNodeSeparateXYZ',-1060,-50)
    wire(incoming.outputs['Incoming'],vertical.inputs[0])
    def mathnode(op,x,y,a,b=None,c=None,clamp=False):
        m=get('ShaderNodeMath',x,y)
        m.operation=op;m.use_clamp=clamp
        for j,v in enumerate((a,b,c)):
            if v is None:continue
            if isinstance(v,(float,int)):m.inputs[j].default_value=v
            else:wire(v,m.inputs[j])
        return m.outputs[0]
    altitude=mathnode('ABSOLUTE',-854,-121,vertical.outputs['Z'])
    horizon=mathnode('MULTIPLY_ADD',-632,-64,altitude,-1.56,1,True)
    fade=get('ShaderNodeMapRange',-835,304)
    fade.clamp=True
    fade.interpolation_type='SMOOTHSTEP'
    for i,v in enumerate([26.,549.,0.,.532],1):fade.inputs[i].default_value=v
    wire(eye.outputs['View Distance'],fade.inputs[0])
    factor=mathnode('MULTIPLY',-374,130,horizon,fade.outputs[0])
    weight=mathnode('MULTIPLY',-84,194,factor,light.outputs['Is Camera Ray'])
    haze=get('ShaderNodeEmission',-62,-269)
    haze.inputs['Color'].default_value=(.572,.704,.885,1.)
    haze.inputs['Strength'].default_value=.814
    entry=get('NodeGroupInput',-91,-62)
    mix=get('ShaderNodeMixShader',172,136)
    wire(weight,mix.inputs[0]);wire(entry.outputs[0],mix.inputs[1]);wire(haze.outputs[0],mix.inputs[2])
    end=get('NodeGroupOutput',437,136)
    wire(mix.outputs[0],end.inputs[0])
    return tree
perspective=sky_distance()
def material(key):
    if key in mats:return mats[key]
    rec=data['mat'][key]
    k=rec['k'];color=rgb(rec['rgb'])
    m=bpy.data.materials.new(key)
    m.diffuse_color=color
    if m.node_tree is None:m.use_nodes=True
    nt=m.node_tree
    nt.nodes.clear()
    wire=nt.links.new
    out=add_node(nt,'ShaderNodeOutputMaterial',1035,168)
    shader=add_node(nt,'ShaderNodeBsdfPrincipled',187,158)
    shader.inputs['Roughness'].default_value=rec['r']
    shader.inputs['Metallic'].default_value=rec['m']
    shader.inputs['Specular IOR Level'].default_value=.28
    if k in ('glass','water','board'):
        shader.inputs['Coat Weight'].default_value=.38 if k=='glass' else .63
        shader.inputs['Coat Roughness'].default_value=.086 if k=='glass' else .108
        shader.inputs['IOR'].default_value=1.35 if k=='water' else 1.48
    leaf=k in ('leaf','bloom')
    if leaf:shader.inputs['Specular IOR Level'].default_value=.119
    if k=='board':shader.inputs['Alpha'].default_value=.54
    attr=add_node(nt,'ShaderNodeVertexColor',-1287,171)
    attr.layer_name='明暗'
    ob=add_node(nt,'ShaderNodeObjectInfo',-1291,-38)
    tint=product(nt,attr.outputs['Color'],ob.outputs['Color'],-1068,182)
    tint=product(nt,tint,color,-845,192)
    if rec['tex']:
        fn=rec['tex']
        tex=picture(nt,fn,-861,607)
        tint=product(nt,tint,tex.outputs['Color'],-445,302)
        if rec['n']:
            normal_name=Path(fn).stem+'_n.jpg'
            if (TEX/normal_name).is_file():
                ntex=picture(nt,normal_name,-832,-173,True)
                n=add_node(nt,'ShaderNodeNormalMap',-296,-143)
                n.inputs['Strength'].default_value=rec['n']
                wire(ntex.outputs['Color'],n.inputs['Color'])
                wire(n.outputs['Normal'],shader.inputs['Normal'])
    wire(tint,shader.inputs['Base Color'])
    surface=shader.outputs[0]
    if leaf:
        translucent=add_node(nt,'ShaderNodeBsdfTranslucent',162,391)
        wire(tint,translucent.inputs['Color'])
        mix=add_node(nt,'ShaderNodeMixShader',451,279)
        mix.inputs[0].default_value=.31 if k=='leaf' else .22
        wire(shader.outputs[0],mix.inputs[1]);wire(translucent.outputs[0],mix.inputs[2])
        surface=mix.outputs[0]
    if k not in ('water','ripple','koi','spray'):
        mist=add_node(nt,'ShaderNodeGroup',707,202)
        mist.node_tree=perspective
        wire(surface,mist.inputs[0]);surface=mist.outputs[0]
    if rec['a']:
        cmp=add_node(nt,'ShaderNodeMath',-131,645)
        cmp.operation='GREATER_THAN'
        cmp.inputs[1].default_value=rec['a']
        wire(tex.outputs['Alpha'],cmp.inputs[0])
        transparent=add_node(nt,'ShaderNodeBsdfTransparent',194,612)
        mix=add_node(nt,'ShaderNodeMixShader',874,496)
        wire(cmp.outputs[0],mix.inputs[0])
        wire(transparent.outputs[0],mix.inputs[1])
        wire(surface,mix.inputs[2])
        surface=mix.outputs[0]
        m.surface_render_method='DITHERED'
    if k=='paint':
        # Flat paint above the substrate should not cast a second silhouette.
        light=add_node(nt,'ShaderNodeLightPath',135,-483)
        clear=add_node(nt,'ShaderNodeBsdfTransparent',439,-461)
        mix=add_node(nt,'ShaderNodeMixShader',923,-283)
        wire(light.outputs['Is Shadow Ray'],mix.inputs[0])
        wire(surface,mix.inputs[1]);wire(clear.outputs[0],mix.inputs[2])
        surface=mix.outputs[0]
    if k=='sign':
        shader.inputs['Metallic'].default_value=.22
        shader.inputs['Coat Weight'].default_value=.23
    if k=='water':
        # Thin pond surface, with true reflected geometry and a shallow pond bed.
        shader.inputs['IOR'].default_value=1.333
        shader.inputs['Coat Weight'].default_value=.11
        shader.inputs['Coat Roughness'].default_value=.063
        shader.inputs['Metallic'].default_value=0.
        shader.inputs['Transmission Weight'].default_value=.45
        shader.inputs['Roughness'].default_value=.101
        shader.inputs['Specular IOR Level'].default_value=.682
        tintglass=add_node(nt,'ShaderNodeBsdfTransparent',136,-97)
        tintglass.inputs['Color'].default_value=(.738,.932,.749,1.)
        mix=add_node(nt,'ShaderNodeMixShader',473,284)
        mix.inputs[0].default_value=.188
        wire(surface,mix.inputs[1]);wire(tintglass.outputs[0],mix.inputs[2])
        surface=mix.outputs[0]
    if k=='ripple':shader.inputs['Alpha'].default_value=.183
    if k in ('leaf','bloom'):
        wire(tint,shader.inputs['Emission Color'])
        pink=key in ('海棠','海棠浅','花瓣内','花瓣外','花冠','蓓蕾','海棠 · 花冠','海棠 · 红蕾','海棠 · 零落')
        strength=.58 if pink else .451 if key in ('白槐','槐瓣','白蕊','槐蕊') else .217
        shader.inputs['Emission Strength'].default_value=strength
    if k=='spray':
        shader.inputs['Alpha'].default_value={'薄水帘':.106,'涧流':.213,'迸溅':.801}.get(key,.517)
        shader.inputs['Specular IOR Level'].default_value=.941
        shader.inputs['IOR'].default_value=1.333
        shader.inputs['Coat Weight'].default_value=.58
        shader.inputs['Coat Roughness'].default_value=.046
        if key in ('迸溅','水花','涧流'):
            wire(tint,shader.inputs['Emission Color'])
            shader.inputs['Emission Strength'].default_value={'迸溅':.554,'水花':.123,'涧流':.067}[key]
    wire(surface,out.inputs['Surface'])
    mats[key]=m
    return m
dtype=np.dtype([('p','<f4',3),('uv','<f4',2),('c','u1',3),('size','u1')])
def make_shape(name,rec):
    mesh=bpy.data.meshes.new(name)
    chunks=[]
    indices=[]
    for mk,(off,n) in rec['b'].items():
        buf=np.frombuffer(geom,dtype=dtype,count=n,offset=off)
        chunks.append(buf)
        count=np.count_nonzero(buf['size'])
        indices.append(np.full(count,len(indices),dtype=np.int32))
        mesh.materials.append(material(mk))
    if not chunks:raise ValueError(name)
    vb=np.concatenate(chunks)
    slots=np.concatenate(indices)
    xyz=vb['p'].copy()
    xyz[:,1]*=-1
    # Weld vertices for editable architecture while retaining per-corner UVs and colour.
    verts,inv=np.unique(np.round(xyz,5),axis=0,return_inverse=True)
    n=len(vb)
    mesh.vertices.add(len(verts))
    mesh.vertices.foreach_set('co',verts.astype(np.float32).ravel())
    mesh.loops.add(n)
    mesh.loops.foreach_set('vertex_index',inv.astype(np.int32).ravel())
    mesh.polygons.add(len(slots))
    mesh.polygons.foreach_set('loop_start',np.flatnonzero(vb['size']).astype(np.int32))
    mesh.polygons.foreach_set('material_index',slots)
    smooth=np.array([bool(data['mat'][k].get('smooth')) for k in rec['b']],dtype=np.bool_)
    # An unset sharp_face layer in Blender 5 leaves the entire welded
    # building smooth. Use the angle between adjacent faces to keep the
    # jambs crisp, while preserving round columns and curved beam fronts.
    by_angle=not np.any(smooth)
    shading=np.ones(len(slots),dtype=np.bool_) if by_angle else smooth[slots]
    mesh.polygons.foreach_set('use_smooth',shading)
    mesh.update(calc_edges=True)
    uv=mesh.uv_layers.new(name='UV',do_init=False)
    uv.data.foreach_set('uv',np.ascontiguousarray(vb['uv'],np.float32).ravel())
    attr=mesh.color_attributes.new(name='明暗',type='BYTE_COLOR',domain='CORNER')
    colors=np.ones((n,4),np.float32)
    colors[:,:3]=vb['c'].astype(np.float32)/255.
    attr.data.foreach_set('color_srgb',colors.ravel())
    if mesh.validate(verbose=False):print('validated',name,flush=True)
    mesh.update()
    if by_angle:mesh.set_sharp_from_angle(angle=radians(36.5))
    return mesh
start=time.time()
for i,(name,rec) in enumerate(data['meshes'].items()):
    if not rec['b']:continue
    assets[name]=make_shape(name,rec)
    if i%20==0:print(f'{i+1:03d}  {name}  {time.time()-start:.1f}s',flush=True)
for site_index,s in enumerate(data['sites']):
    key,x,y,z,a,sx,sy,sz,r,g,b,layer=s
    if key not in assets:continue
    m=data['meshes'][key]
    layer=get_layer(layer or m['layer'])
    obj=bpy.data.objects.new(key,assets[key])
    layer.objects.link(obj)
    parent=parent_of.get(site_index)
    if parent is not None:
        obj.parent=parent
        dx=x-parent.location.x;dy=-y-parent.location.y
        t=-parent.rotation_euler.z
        obj.location=(dx*cos(t)-dy*sin(t),dx*sin(t)+dy*cos(t),z)
        obj.rotation_euler.z=t-a
        obj['所属编号']=parent['校正编号']
    else:
        obj.location=(x,-y,z)
        obj.rotation_euler.z=-a
    obj.scale=(sx,sy,sz)
    obj.color=tuple((v/255.)**2.2 for v in (r,g,b))+(1.,)
    if not m['shadow']:obj.visible_shadow=False
    if key[:2].isdigit():
        obj['示意图编号']=int(key[:2])
    if m['detail']=='grass':
        obj.visible_glossy=False
print('building instances complete',len(scene.objects),time.time()-start,flush=True)
world=bpy.data.worlds.new('四月晴空')
scene.world=world
if world.node_tree is None:world.use_nodes=True
nt=world.node_tree;nt.nodes.clear()
env=add_node(nt,'ShaderNodeTexEnvironment',-620,0)
env.image=bpy.data.images.load(str(TEX/'sky.hdr'))
clamp=add_node(nt,'ShaderNodeVectorMath',-260,0)
clamp.operation='MINIMUM'
clamp.inputs[1].default_value=(5.,4.94,4.85)
nt.links.new(env.outputs['Color'],clamp.inputs[0])
background=add_node(nt,'ShaderNodeBackground',-45,0)
nt.links.new(clamp.outputs[0],background.inputs[0])
# A softer sky fill opens up the tree shadows and keeps the visible sky intact.
lightpath=add_node(nt,'ShaderNodeLightPath',-478,-265)
energy=add_node(nt,'ShaderNodeMath',-229,-239)
energy.operation='MULTIPLY_ADD'
nt.links.new(lightpath.outputs['Is Camera Ray'],energy.inputs[0])
energy.inputs[1].default_value=-1.778
energy.inputs[2].default_value=2.59
nt.links.new(energy.outputs[0],background.inputs[1])
worldout=add_node(nt,'ShaderNodeOutputWorld',180,0)
nt.links.new(background.outputs[0],worldout.inputs['Surface'])
sun=bpy.data.lights.new('东南晨光','SUN')
sun.energy=3.12
sun.angle=radians(.76)
sun.color=(1.0,.897,.758)
sun_obj=bpy.data.objects.new('东南晨光',sun)
cam_layer.objects.link(sun_obj)
sun_obj.location=(70,-44,62)
sun_obj.rotation_euler=Vector((-.556,.377,-.741)).to_track_quat('-Z','Y').to_euler()
shots=[
    ('东门 · 校名石',(1056.82,581.53,1.857),(926.72,581.53,3.257),27.33),
    ('北拱门',(968.92,497.37,1.67),(906.94,491.365,4.21),24),
    ('图书馆与圆池',(701.624,467.996,1.778),(727.69,401.432,7.736),20.245),
    ('海棠花下',(833.2,482.28,1.68),(774,482.04,2.26),18.1),
    ('篮球场边的树荫',(641.78,484,1.695),(641.78,666,2.38),23),
    ('体育馆与球场',(605.44,611.81,1.74),(583.91,672,5.752),22.27),
    ('南院 · 池畔白桥',(720.72,697.74,1.66),(752.37,692.77,1.8),22.19),
    ('南院弧廊',(751.58,717.95,1.71),(763.58,742.3,2.43),19.5),
    ('食堂和艺术厅',(640.27,464.58,1.73),(609.91,411.92,4.313),20.27),
    ('跑道西看台',(327.45,679.6,1.74),(316.03,547.72,.21),19.45),
    ('西北宿舍',(509.9,284.91,1.73),(261,282.45,6.03),27.8),
    ('教学楼庭院',(816.26,653,1.66),(816.51,584,4.49),22),
    ('校园鸟瞰',(587.32,966.043,257),(587.32,545.979,0),23.91),
    ('操场上空',(379,790,103),(587,442,1),22),
    ('校园俯视 · 对齐编号图',(590,443,590),(590,443,0),32),
    ('白槐初开',(639.4,516.39,1.689),(636.17,518.13,2.055),27.8),
    ('海棠与水池',(752.57,474.268,1.7),(751.992,472.578,1.883),29.24),
    ('桥上看东廊',(810.5,436,2.189),(861.45,436,1.31),26.7),
    ('图书馆倒影',(724.41,464.12,1.696),(726.93,403.12,5.429),18.87),
    ('水榭临栏',(862.5,434.32,2.13),(826,435,1.5),17.01),
    ('廊下看桥',(875.4,434.35,1.83),(861,434.32,2.16),20.85),
    ('南院 · 弧形柱廊',(776.58,737.8,1.79),(743.78,760.3,3.91),20.74),
    ('南院 · 浮雕石柱',(737.68,669,1.72),(735,631,4.36),21.85),
    ('树下 · 球场与槐花',(634,518,1.69),(628,542,4.01),18),
    ('看台望向教学楼',(289.08,534.62,6.567),(522,517,3.8),32.16),
    ('西侧看台',(345.81,489.64,15.24),(289.56,526.66,3.731),22.196),
    ('宿舍楼下',(299.2,294.49,1.727),(305.82,264.6,4.85),18.51),
    ('北弯道旁',(410.64,342.18,1.735),(524.25,341.77,2.81),22.84),
    ('通往图书馆',(760,477,1.67),(715,397,5.11),22.15),
    ('A 楼北庭 · 重檐亭',(795.21,541.67,1.73),(774.38,544.24,3.819),18.85),
    ('教学 A 区北入口',(816.18,528.94,1.67),(816.51,564,4.025),21.72),
    ('南池东岸 · 垂柳跌水',(795.16,695.52,1.737),(768.37,692.97,1.833),25.71),
    ('南院 · 白桥与红柱亭',(732.58,719.77,1.758),(763.42,690.63,1.61),22.742),
    ('北院 · 穿过假山',(754.12,442.4,1.69),(777,441.84,2.42),19.47),
    ('北院 · 隔水望亭',(858.1,434.32,2.097),(792.1,435.62,1.51),23.69),
    ('圆池 · 六尾跃鱼',(709.06,450.12,1.737),(726.9,445.8,2.308),20.211),
    ('南拱门 · 春联与石墩',(928.576,667.649,1.549),(907.21,674.09,3.944),19.512),
    ('中线望向看台',(424.52,535,1.758),(289.48,534.63,3.752),37.95),
    ('西直道 · 活动台架',(323.31,634.75,1.67),(308.0,621.65,1.882),20.874),
    ('北院 · 高树与海棠',(741.94,489.48,1.694),(906.93,491.04,2.593),20.942),
    ('北拱门里望向校园',(906.81,491.365,1.71),(743,489.28,2.1),21.72),
    ('平桥南端 · 实验楼',(805.82,452.36,1.689),(850,389,8.715),21.19),
    ('主路上空 · 北院全景',(652.38,497.3,41.92),(886.37,491.05,-8.79),18.736),
    ('枝梢上的白花苞',(638.47,518.28,1.702),(636.83,518.22,2.266),30.23),
    ('南院 · 隔路看五柱',(758.7974,667.1697,1.6429),(747.0887,649.8327,3.1639),33.683),
    ('南院 · 柱间看圆窗',(731.3256,640.8905,1.4964),(736.2969,620.5693,7.4121),16.746),
    ('东廊 · 漏窗看柳',(863.3127,443.6213,1.971),(830.3127,448.1423,.794),44.18),
    ('东岸 · 隔柳看跌水',(796.837,696.386,1.737),(767.38,695.981,1.373),37.416),
    ('望向教学 C 区与看台南端',(490,535.28,23.991),(271.07,726.78,5.532),81.46),
    ('思想者与 B 区弧窗',(755.22,719.7,1.72),(784.81,760.3,4.517),23.14),
    ('球场边 · 阶梯教室长窗',(640.68,540.5,1.685),(686.12,561.31,4.07),17.899),
    ('阶梯教室西门回望球场',(655.23,572.84,2.421),(575.11,564,2.148),19.04),
    ('航拍对照 · 篮球场向北',(629.565,655.946,35.467),(627.26,495.963,3.212),26.958),
    ('食堂门前 · 回望艺术厅',(635.8,485.83,1.725),(592.66,454.18,3.229),21.85),
    ('南面外梯 · 半圆窗',(637.37,427.57,1.713),(606.33,403.25,5.495),17.9),
    ('航拍对照 · 球场向东',(526.759,531.774,33.87),(686.651,525.913,-2.945),27.061),
    ('操场南端 · 玻璃与红褐立柱',(309.62,518.43,3.326),(469.53,747.42,8.117),42.97),
    ('南侧用房 · 操场上空近看',(463.81,604.22,27.178),(443.37,752.99,9.772),31.4),
    ('C 区前庭',(281.03,688.30,1.69),(281.03,728.7,3.17),10.892),
    ('航拍对照 · 北院向东',(676.04,487.925,45.913),(835.92,494.115,12.864),22.92),
    ('校名与 A 区正门',(998.17,582.67,1.633),(922.83,581.53,7.28),23.16),
    ('北院 · 办公楼西面',(857.13,489.51,1.703),(903.7,504.63,4.591),22.08),
    ('白楼 · 东立面',(1000.23,512.8,14.164),(916.17,563.42,6.907),24.76),
    ('校门北侧 · 门廊',(1041.693,568.354,1.663),(1013.46,547.223,3.411),22.113),
    ('东门全景',(1058.81,565.3,1.647),(983.27,587.12,4.136),23.86),
    ('航拍对照 · 西翼与圆池',(631.471,580.984,29.955),(714.553,444.246,-4.693),25.247),
    ('图书馆与实验楼',(692.43,486.82,28.012),(766.79,408.85,6.412),21.132),
    ('实验楼 · 东端',(986.48,443.61,5.221),(899.21,402.77,9.312),28.12),
    ('图书馆 · 南面窗列',(713.12,469.51,1.684),(727.21,405.58,8.017),23.59),
    ('图书馆 · 西翼',(624.79,475.94,13.032),(677.41,413.1,8.258),26.76),
    ('实验楼 · 南墙台阶',(782.23,459.42,15.843),(857.54,406.28,11.57),28.56),
    ('实验楼 · 西端楼梯',(772.91,417.78,6.918),(795.21,392.73,8.514),23.19),
    ('实验楼 · 屋顶',(839.62,319.36,44.217),(850.87,395.22,10.8),22.93),
    ('临水长廊 · 向东',(828.2,415.54,1.991),(862.17,415.54,1.807),18.641),
    ('教学 B 区 · 南院主入口',(836.82,705.47,1.73),(827.55,746.36,6.91),18.41),
    ('教学 B 区 · 楼后浅棚',(878.46,794.88,5.633),(833.48,772.68,6.133),22.83),
    ('教学 B 区 · 东端',(982.18,722.71,1.799),(915.25,756.64,7.174),27.22),
    ('教学 B 区与南院',(741.18,660.21,31.738),(815.82,734.46,4.98),22.85),
    ('南侧球场 · 朝北',(677.36,784.23,5.879),(676.16,714.41,3.176),26.19),
    ('二号宿舍 · 门前',(416.56,294.63,1.692),(421.56,264.5,5.42),18.981),
    ('宿舍区 · 西端',(289.17,283.54,1.737),(234.47,286.39,5.42),23.31),
    ('航拍对照 · 田径场北侧',(369.62,543.56,26.317),(370.12,307.21,7.66),26.28),
    ('五栋宿舍的间距与屋顶',(552.16,385.83,63.96),(380.46,269.79,3.282),22.4),
    ('一号宿舍 · 西侧梯厅',(439.61,273.37,4.618),(448.38,313.61,5.78),24.711),
    ('生活区 · 北排',(322.2,282.17,48.195),(356.68,191.33,5.976),20.72),
    ('生活区 · 洗浴中心',(479.17,263.75,1.681),(490.57,221.62,2.618),22.19),
    ('生活区 · 教师公寓',(326.74,233.4,1.662),(327.85,204.4,5.276),19.96),
    ('生活区 · 西北院',(299.71,215.84,1.717),(289.96,183.32,3.262),19.89),
    ('泵房与北弯道',(265,374.88,1.697),(220.71,375.37,2.537),22.31),
    ('图书馆北侧 · 棚间小房',(779.86,372.45,1.687),(793.69,352.42,2.09),20.61),
    ('图书馆北侧两个长棚',(624.54,359.48,19.72),(793.69,343.42,3.428),30.22),
    ('东门 · 由校名石北侧走入校园',(1033.24,568.34,1.69),(933,568.34,3.57),19.09),
    ('图册 07 · 图书馆南立面',(704.666,470.94,1.175),(737.448,355.505,17.43),24.899),
    ('图册 08 · 圆池及实验楼端部',(728.968,470.94,1.016),(773.292,359.426,8.705),22.814),
]
# Move the matching compositions along with their subjects. Panoramas
# and views without a single principal subject retain their own independent ground anchors.
sys.path.insert(0,str(BASE))
import layout
frame_owners={1:'31',2:'E1',3:'04',5:'33',6:'22',7:'S6',8:'S1',9:'16',
              10:'23',11:'12',12:'01',16:'33',18:'N4',19:'N1',20:'N6',21:'N6',22:'S1',23:'S2',24:'33',25:'24',26:'24',27:'14',28:'23',29:'04',30:'N10',31:'01',32:'S7',33:'S6',34:'N9',35:'N6',36:'N1',37:'E2',38:'24',39:'24',41:'E1',44:'33',45:'S2',46:'S2',47:'N6',48:'S7',49:'03',50:'02',51:'06',52:'06',54:'21',55:'16',57:'32',58:'32',59:'03',61:'01',62:'E1',63:'08',64:'30',65:'31',67:'04',68:'05',69:'04',70:'04',71:'05',72:'05',73:'05',74:'N5',75:'02',76:'02',77:'02',78:'02',79:'26',80:'12',81:'15',84:'11',86:'17',87:'18',88:'19',89:'28',90:'29',92:'31',93:'04',94:'04'}
cams={}
for idx,(title,point,target,focal) in enumerate(shots,1):
    if idx in frame_owners:
        spec=data['layout'][frame_owners[idx]]
        point=(*layout.uv(spec,*point[:2]),point[2])
        target=(*layout.uv(spec,*target[:2]),target[2])
    if idx==42:
        point=(*layout.uv(data['layout']['N4'],*point[:2]),point[2])
        target=(*layout.uv(data['layout']['05'],*target[:2]),target[2])
    cd=bpy.data.cameras.new(title)
    ob=bpy.data.objects.new(f'镜头 {idx:02d} · '+title,cd)
    cam_layer.objects.link(ob)
    cd.lens=focal;cd.clip_start=.061;cd.clip_end=1900
    cd.sensor_width=36
    # Keep the C facade upright and frame both wings from below the stands.
    if idx==59:cd.shift_y=.064
    if idx in (37,45,46,48):
        cd.sensor_fit='VERTICAL'
        cd.sensor_height=36
    if idx==48:
        cd.dof.use_dof=True
        cd.dof.aperture_blades=9
        cd.dof.aperture_fstop=9.13
        cd.dof.focus_distance=11.294
    if idx==47:
        cd.dof.use_dof=True
        cd.dof.aperture_blades=11
        cd.dof.aperture_fstop=17.6
        cd.dof.focus_distance=15.35
    if idx in (16,17,44):
        cd.dof.use_dof=True
        cd.dof.aperture_blades=9
        cd.dof.aperture_fstop=4.18 if idx==16 else 3.245 if idx==17 else 4.18
        cd.dof.focus_distance=1.79 if idx==16 else .751 if idx==17 else .976
    if idx==15:
        cd.type='ORTHO'
        # Match the north-up diagram (70, 0) .. (1110, 886). Keeping
        # the vertical span fixed also shows the school at 16:9.
        cd.sensor_fit='VERTICAL'
        cd.ortho_scale=886*.478
    ob.location=tr(*point)
    if idx==15:
        ob.rotation_euler=(0.,0.,0.)
        ob['输出像素']='4160 × 3544，同编号示意图。预览可用 1040 × 886。'
    else:ob.rotation_euler=(Vector(tr(*target))-ob.location).to_track_quat('-Z','Y').to_euler()
    cams[idx]=ob
scene.camera=cams[13]
scene.render.engine='CYCLES'
scene.cycles.samples=64
scene.cycles.use_denoising=True
scene.cycles.max_bounces=5
scene.cycles.diffuse_bounces=3
scene.cycles.glossy_bounces=3
scene.cycles.transparent_max_bounces=32
scene.cycles.adaptive_threshold=.034
scene.render.resolution_x=1920
scene.render.resolution_y=1080
scene.render.resolution_percentage=100
scene.render.film_transparent=False
scene.render.image_settings.file_format='PNG'
scene.render.image_settings.color_mode='RGB'
scene.render.filepath='//春日校园.png'
scene.view_settings.view_transform='AgX'
try:scene.view_settings.look='AgX - Base Contrast'
except Exception:pass
scene.view_settings.exposure=.118
try:
    cycles=bpy.context.preferences.addons['cycles'].preferences
    if any(d.type=='OPTIX' for d in cycles.get_devices_for_type('OPTIX')):
        cycles.compute_device_type='OPTIX'
        for d in cycles.devices:d.use=d.type=='OPTIX'
        scene.cycles.device='GPU'
except Exception as exc:print('Cycles device',exc)
for sa in bpy.data.screens:
    for a in sa.areas:
        if a.type!='VIEW_3D':continue
        sp=a.spaces.active
        sp.clip_end=2400;sp.clip_start=.08
        sp.overlay.show_overlays=False
        sp.region_3d.view_perspective='CAMERA'
        sp.region_3d.view_camera_zoom=11
        sp.region_3d.view_distance=306
        sp.region_3d.view_rotation=scene.camera.rotation_euler.to_quaternion()
        sp.region_3d.view_location=(1.,-11.,4.)
        sp.shading.type='MATERIAL'
        sp.shading.use_scene_world=True
        sp.shading.use_scene_lights=True
        sp.shading.color_type='MATERIAL'
        sp.shading.light='STUDIO'
        sp.shading.studiolight_rotate_z=0
        sp.shading.background_type='WORLD'
bpy.context.view_layer.update()
scene['作品']='咸水沽一中 · 海棠花开'
scene['方向与比例']='X 向东，Y 向北，Z 向上。1 Blender 单位对应 1 米。'
scene['精度']='外景按资料重建，尺度估计。室内省略。网球场、南侧用房及植物品种与位置未核实。'
scene['说明']='同目录的网页可直接键鼠漫游。01–33 与示意图对应。整体移动请在 00 位置校正 集合选编号控制物体。网页需重建以同步。'
txt=bpy.data.texts.new('请先读我 · 咸一中')
desc=BASE.parent/'说明.md'
txt.write(desc.read_text(encoding='utf8') if desc.exists() else scene['说明']+'\n'+scene['精度'])
if '--no-save' not in options:
    bpy.context.preferences.filepaths.save_version=0
    for img in bpy.data.images:
        if img.source!='FILE':continue
        original=Path(img.filepath)
        buf=original.read_bytes()
        img.filepath_raw='//贴图/'+original.name
        img.pack(data=buf,data_len=len(buf))
        if not img.packed_file or img.packed_file.size!=len(buf):
            raise RuntimeError('Image was not packed: '+img.name)
    print('Packed',sum(1 for im in bpy.data.images if im.packed_file),'images',flush=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(BUILD/'海棠花开.blend'),compress=True,check_existing=False,relative_remap=False)
    print('Saved packed model',time.time()-start,flush=True)
if '--views' in options:
    setting=int(options[options.index('--samples')+1]) if '--samples' in options else 4
    scale=int(options[options.index('--width')+1]) if '--width' in options else 864
    scene.render.resolution_x=scale
    scene.render.resolution_y=round(scale*9/16)
    scene.cycles.samples=setting
    scene.cycles.adaptive_threshold=.084 if setting<10 else .035
    scene.cycles.use_denoising=setting>1
    for idx in options[options.index('--views')+1].split(','):
        scene.camera=cams[int(idx)]
        # The reference for the arch is a vertical photograph.
        scene.render.resolution_y=round(scale*{15:886/1040,37:4/3,45:1.5,46:123/97,47:.75,48:4/3,93:532/883,94:.75}.get(int(idx),9/16))
        scene.render.filepath=str(BUILD/f'cycle-{idx}.png')
        bpy.ops.render.render(write_still=True)
        print('Shot',idx,time.time()-start,flush=True)
