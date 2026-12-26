"""校园建模共用几何。米制，以原俯视示意图为索引。x 向东，y 向南，z 向上。"""
from math import *
import os, json, random, struct
from contextlib import contextmanager
from pathlib import Path
from collections import defaultdict

ROOT=Path(__file__).resolve().parent
BUILD=Path(os.environ.get("CAMPUS_BUILD",ROOT/"build")).resolve()
TEX=BUILD/'tex'
TEX.mkdir(parents=True,exist_ok=True)
S=.478
def X(v): return (v-580)*S
def Y(v): return (v-490)*S
def P(x,y,z=0): return (X(x),Y(y),z)
def mix(a,b,t): return a+(b-a)*t
def mixv(p,q,t): return tuple(mix(x,y,t) for x,y in zip(p,q))
def add(a,b): return (a[0]+b[0],a[1]+b[1],a[2]+b[2])
def sub(a,b): return (a[0]-b[0],a[1]-b[1],a[2]-b[2])
def mul(p,v): return (p[0]*v,p[1]*v,p[2]*v)
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(p): return mul(p,1/max(.00000001,hypot(*p)))
def uvrect(w=1,h=1,u=0,v=0):return [(u,v),(u+w,v),(u+w,v+h),(u,v+h)]
def arcpoints(x,y,r,a=0,b=tau,n=36,z=0):return [(x+r*cos(mix(a,b,i/n)),y+r*sin(mix(a,b,i/n)),z) for i in range(n+1)]
def circle(x,y,r,z=0,n=32):return arcpoints(x,y,r,0,tau,n,z)[:-1]
def seql(a,b,n):return [mix(a,b,j/max(1,n-1)) for j in range(n)]
def palette(v):
    if isinstance(v,str): return tuple(int(v[i:i+2],16) for i in (0,2,4))
    if isinstance(v,(int,float)):v=(v,v,v)
    return tuple(max(0,min(255,int(x*255+.5))) for x in v)

mats={}
def mat(k,h='ffffff',tex='',tile=1,rough=.78,metal=0.,norm=0.,clip=0.,kind=''):
    mats[k]=dict(rgb=h,tex=tex,tile=tile,r=rough,m=metal,n=norm,a=clip,k=kind)
    return k
meshes={}
locations=[]
walls=[]
heights=[]
anchors=[]
# Keep membership at construction time. An air conditioner or a railing may
# use a shared mesh while still belonging to a single numbered building.
membership={'sites':[], 'walls':[], 'floor':[]}
_assembly=[]
@contextmanager
def assembly(key):
    _assembly.append(key)
    try:yield
    finally:_assembly.pop()
def owner():
    return _assembly[-1] if _assembly else (cur_id or '')
_stack=[(0,0,0,1,0)]
cur=None
cur_id=None
_v=struct.Struct('<fffffBBBB')
def xf(x,y,z):
    dx,dy,dz,c,s=_stack[-1]
    return dx+c*x-s*y,dy+s*x+c*y,dz+z
@contextmanager
def at(x=0,y=0,z=0,a=0):
    p=xf(x,y,z)
    c,s=_stack[-1][3:];ca=cos(a);sa=sin(a)
    _stack.append((*p,c*ca-s*sa,s*ca+c*sa))
    try:yield
    finally:_stack.pop()

@contextmanager
def group(name,collection='',x=0,y=0,z=0,a=0,asset=False,detail='',shadow=True):
    global cur,cur_id,_stack
    if name in meshes:raise ValueError('同名模型 '+name)
    old=cur,cur_id,_stack
    if not asset:
        place(name,x,y,z,a)
        membership['sites'][-1]=_assembly[-1] if _assembly else name
    cur=defaultdict(bytearray)
    cur_id=name
    meshes[name]=dict(layer=collection,geom=cur,detail=detail,shadow=shadow,asset=asset,
                      pivot=None if asset else tuple(locations[-1][1:5]))
    _stack=[(0,0,0,1,0)]
    try:yield
    finally:cur,cur_id,_stack=old

def place(name,x=0,y=0,z=0,a=0,scale=1,tint=1,layer=''):
    if isinstance(scale,(int,float)):scale=(scale,)*3
    p=xf(x,y,z);a+=atan2(_stack[-1][4],_stack[-1][3])
    if cur_id and not meshes[cur_id].get('asset',False):
        # A local transform inherits the footprint origin and yaw of its parent.
        parent=meshes[cur_id].get('pivot')
        if parent is not None:
            tx,ty,tz,aa=parent
            p=(tx+p[0]*cos(aa)-p[1]*sin(aa),ty+p[0]*sin(aa)+p[1]*cos(aa),tz+p[2])
            a+=aa
    locations.append([name,*p,a,*scale,*palette(tint),layer])
    membership['sites'].append(owner())


def global_pt(x,y,z=0):
    px,py,pz=xf(x,y,z)
    pivot=meshes[cur_id].get('pivot') if cur_id else None
    if not pivot:return px,py,pz
    tx,ty,tz,a=pivot
    return tx+px*cos(a)-py*sin(a),ty+px*sin(a)+py*cos(a),tz+pz

def solid(x,y,w,d,kind='wall'):
    # Oriented rectangle, centred at (x,y).
    xx,yy,_=global_pt(x,y)
    u,v,_=global_pt(x+1,y)
    record=[xx,yy,w*.5,d*.5,u-xx,v-yy,kind]
    if cur_id and cur_id[:2].isdigit() and kind=='wall' and 1<=int(cur_id[:2])<=33:
        record.append(int(cur_id[:2]))
    walls.append(record)
    membership['walls'].append(owner())

def hitline(a,b,w=.1,kind='wall'):
    x,y=a[:2];u,v=b[:2]
    with at((x+u)*.5,(y+v)*.5,0,atan2(v-y,u-x)):solid(0,0,hypot(u-x,v-y),w,kind)
def step(x,y,w,d,h,*,overhead=False):
    x0,y0,z=global_pt(x,y,0);x1,y1,_=global_pt(x+1,y,0)
    surface=[x0,y0,w/2,d/2,x1-x0,y1-y0,h+z]
    if overhead:surface.append(True)
    heights.append(surface)
    membership['floor'].append(owner())
def mark(code,name,x,y):
    anchors.append([code,name,X(x),Y(y)])

def face(k,pts,uv=None,t=1,cols=None):
    # Faces are wound outward after swapping the local south and up axes.
    if len(pts) not in (3,4):raise ValueError(len(pts))
    geom=cur[k];n=len(pts)
    if uv is None:
        sc=mats[k]['tile']
        uv=uvrect(dist(pts[0],pts[1])/sc,dist(pts[0],pts[-1])/sc)
    col=palette(t)
    dx,dy,dz,c,s=_stack[-1]
    for i,((x,y,z),(u,v)) in enumerate(zip(pts,uv)):
        geom.extend(_v.pack(dx+c*x-s*y,dy+s*x+c*y,dz+z,u,v,*(palette(cols[i]) if cols else col),n if i==0 else 0))

def quad(k,x1,y1,x2,y2,z,t=1,uv=None,cols=None):
    tile=mats[k]['tile']
    face(k,[(x1,y2,z),(x2,y2,z),(x2,y1,z),(x1,y1,z)],uv or uvrect((x2-x1)/tile,(y2-y1)/tile,x1/tile,-y2/tile),t,cols)
def rect(k,x,y,w,d,z,t=1,uv=None):quad(k,x-w*.5,y-d*.5,x+w*.5,y+d*.5,z,t,uv)
def flat(k,x1,y1,x2,y2,z=0,t=1):quad(k,X(x1),Y(y1),X(x2),Y(y2),z,t)
def wall(k,x1,y1,x2,y2,z,h,t=1,uv=None,cols=None):
    face(k,[(x1,y1,z),(x2,y2,z),(x2,y2,z+h),(x1,y1,z+h)],uv,t,cols)
def box(k,x,y,z,w,d,h,t=1,base=False,grad=None,roof=True):
    # Position is the centre of the footprint, at the bottom of the object.
    x0=x-w*.5;x1=x+w*.5;y0=y-d*.5;y1=y+d*.5
    cols=None if grad is None else (grad,grad,t,t)
    wall(k,x0,y1,x1,y1,z,h,t,cols=cols)
    wall(k,x1,y1,x1,y0,z,h,t,cols=cols)
    wall(k,x1,y0,x0,y0,z,h,t,cols=cols)
    wall(k,x0,y0,x0,y1,z,h,t,cols=cols)
    if roof:quad(k,x0,y0,x1,y1,z+h,t)
    if base:face(k,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],t=t)
def block(k,x1,y1,x2,y2,z,h,t=1,**kw):
    box(k,X((x1+x2)/2),Y((y1+y2)/2),z,(x2-x1)*S,(y2-y1)*S,h,t,**kw)

def line(k,p,q,w,z,t=1):
    x,y=p[:2];u,v=q[:2];r=hypot(x-u,y-v)
    if r<1.e-5:return
    dx=(y-v)*w*.5/r;dy=(u-x)*w*.5/r
    face(k,[(x+dx,y+dy,z),(u+dx,v+dy,z),(u-dx,v-dy,z),(x-dx,y-dy,z)],t=t)
def beam(k,p,q,w,z,h,t=1,base=False):
    x,y=p[:2];u,v=q[:2]
    with at((x+u)*.5,(y+v)*.5,0,atan2(v-y,u-x)):
        box(k,0,0,z,hypot(u-x,v-y),w,h,t,base)
def walkline(k,pts,w,z,t=1):
    for p,q in zip(pts,pts[1:]):line(k,p,q,w,z,t)
def ring(k,x,y,r,w,z,a=0,b=tau,n=56,t=1):
    inner=arcpoints(x,y,r-w*.5,a,b,n,z)
    outer=arcpoints(x,y,r+w*.5,a,b,n,z)
    for i in range(n):
        face(k,[inner[i],inner[i+1],outer[i+1],outer[i]],t=t)
def disk(k,x,y,r,z,t=1,n=40,a=0,b=tau):
    pts=arcpoints(x,y,r,a,b,n,z)
    for p,q in zip(pts,pts[1:]):face(k,[(x,y,z),q,p],[(px/mats[k]['tile'],-py/mats[k]['tile']) for px,py,_ in [(x,y,z),q,p]],t)
def tube(k,p,q,r,r2=None,N=7,t=1,caps=False,grad=None):
    if r2 is None:r2=r
    dr=sub(q,p);length=hypot(*dr)
    if length<1e-6:return
    u=unit(dr)
    i=unit(cross((0,0,1) if abs(u[2])<.98 else (0,1,0),u))
    j=cross(u,i)
    a0=None;u0=0;du=tau*r/(N*mats[k]['tile']);dv=length/mats[k]['tile']
    for it in range(N+1):
        a=it*tau/N;vec=add(mul(i,cos(a)),mul(j,sin(a)))
        aa=add(p,mul(vec,r));bb=add(q,mul(vec,r2))
        if it:
            face(k,[aa,a0,b0,bb],uvrect(du,dv,u0,0),t, None if grad is None else [grad,grad,t,t])
            if caps:
                face(k,[p,a0,aa],t=t);face(k,[q,bb,b0],t=t)
            u0+=du
        a0=aa;b0=bb
def col(k,x,y,z,r,h,n=16,t=1,r2=None,caps=True):
    tube(k,(x,y,z),(x,y,z+h),r,r2,n,t,caps)
def chain(k,pts,rad,n=6,t=1):
    for p,q in zip(pts,pts[1:]):tube(k,p,q,rad,N=n,t=t)
def oval(k,x,y,z,rx,ry,rz,t=1,n=10,m=6):
    for j in range(m):
        def lat(i,a):
            b=pi*(i/m-.5)
            return (x+cos(a)*rx*cos(b),y+sin(a)*ry*cos(b),z+sin(b)*rz)
        for i in range(n):
            a=i*tau/n;b=(i+1)*tau/n
            v=[lat(j,b),lat(j,a),lat(j+1,a),lat(j+1,b)]
            if j==0:v.pop(0)
            if j==m-1:v.pop()
            face(k,v,uvrect(1/n,1/m,i/n,j/m),t)

def joint_faces(parts):
    # At joints a cap may be supplied by both beams. Canonicalise it once before
    # either viewer is given the geometry. Preserve colours and UV seams elsewhere.
    import numpy as np
    dtype=np.dtype([('p','<f4',3),('uv','<f4',2),('c','u1',3),('size','u1')])
    keys=[];chunks=[];sizes=[];valid=[]
    for mat,buf in parts.items():
        if not buf:continue
        v=np.frombuffer(buf,dtype=dtype)
        rows=np.flatnonzero(v['size'])
        sizes.append(v['size'][rows])
        pts=np.round(v['p'],5)
        if not np.isfinite(pts).all():raise ValueError('invalid point')
        pts[pts==0.]=0.
        pts=np.ascontiguousarray(pts).view('<V12').ravel()
        corners=pts[rows[:,None]+np.minimum(np.arange(4),sizes[-1][:,None]-1)]
        tri=sizes[-1]==3
        # A triangle's spare slot always repeats the canonical minimum
        # vertex, independent of which corner the writer used to start it.
        short=corners[tri,:3].copy()
        short.sort(axis=1)
        corners[tri,3]=short[:,0]
        corners.sort(axis=1)
        valid.append(((corners[:,0]!=corners[:,1])|tri)&
                     (corners[:,1]!=corners[:,2])&(corners[:,2]!=corners[:,3]))
        keys.append(corners.view('<V48').ravel())
        chunks.append((mat,v))
    if not keys:return
    ids=np.concatenate(keys)
    _,first=np.unique(ids,return_index=True)
    keep=np.zeros(len(ids),bool);keep[first]=True
    keep &= np.concatenate(valid)
    i=0
    for (mat,chunk),counts in zip(chunks,sizes):
        mask=keep[i:i+len(counts)]
        i+=len(counts)
        if mask.all():yield mat,parts[mat]
        elif mask.any():yield mat,chunk[np.repeat(mask,counts)].tobytes()

def pack():
    out={'mat':mats,'meshes':{},'sites':locations,'walls':walls,'floor':heights,'ids':anchors}
    from layout import adjust
    adjust(out,membership)
    with (BUILD/'campus.bin').open('wb') as f:
        for key,d in meshes.items():
            out['meshes'][key]=e={k:v for k,v in d.items() if k in ('layer','detail','shadow')}
            e['b']={}
            for mk,buf in joint_faces(d['geom']):
                if mk not in mats:raise KeyError((key,mk))
                if not buf:continue
                e['b'][mk]=[f.tell(),len(buf)//24]
                f.write(buf)
        print(f"{len(meshes)} models, {len(locations)} placements, {f.tell()//24:,} loops, {len(walls)} colliders")
    missing=set(site[0] for site in locations)-meshes.keys()
    if missing:raise KeyError(missing)
    def roundall(obj):
        if isinstance(obj,float):return round(obj,5)
        if isinstance(obj,(list,tuple)):return [roundall(v) for v in obj]
        if isinstance(obj,dict):return {k:roundall(v) for k,v in obj.items()}
        return obj
    (BUILD/'campus.json').write_text(json.dumps(roundall(out),ensure_ascii=False,separators=(',',':')),encoding='utf8')
