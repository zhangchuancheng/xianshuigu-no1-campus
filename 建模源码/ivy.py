"""图书馆东侧。爬山虎贴着假山的实际石面长，洞口右边是披散的窄叶竹。"""
from finishes import *
import mesh
from layout import FEATURES

rng=random.Random(628061)
r=rng.uniform
mat('岩上 · 碧叶','4d733c','veins.jpg',rough=.73,kind='bloom')
mat('岩上 · 新叶','8ca349','veins.jpg',rough=.67,kind='bloom')
mat('岩上 · 阴叶','345733','veins.jpg',rough=.828,kind='bloom')
mat('岩上 · 竹节','8f9350','chalk.jpg',.78,.815)
mat('岩上 · 细竹','7d9656','veins.jpg',rough=.684,kind='bloom')
mat('岩上 · 浅砖','c2c1b8','chalk.jpg',1.16,.864,norm=.26)

RES=19
def stone_triangles():
    # Read the geometry before packing, in N9's own frame. Stone faces only.
    for k,faces in meshes['北院 · 假山洞']['geom'].items():
        if k not in ('叠石暖灰','叠石青灰','崖壁石隙'):continue
        data=iter(mesh._v.iter_unpack(faces))
        for v in data:
            a,b,c=v[:3],next(data)[:3],next(data)[:3]
            yield a,b,c
            if v[-1]==4:yield a,c,next(data)[:3]

def depth_map(axis):
    # Nearest point looking from the west, north or above the ledges.
    def project(p):
        if axis==2:return p[0]*RES,p[1]*RES,-p[2]
        return p[1-axis]*RES,p[2]*RES,p[axis]
    out={}
    for tri in stone_triangles():
        (a,b,x),(c,d,y),(e,f,z)=map(project,tri)
        u,v,h,k=c-a,d-b,e-a,f-b
        den=u*k-h*v
        if abs(den)<1.e-6:continue
        for i in range(ceil(min(a,c,e)),floor(max(a,c,e))+1):
            for j in range(ceil(min(b,d,f)),floor(max(b,d,f))+1):
                s=((i-a)*k-(j-b)*h)/den
                t=((j-b)*u-(i-a)*v)/den
                if min(s,t,1-s-t)<-.00001:continue
                dep=x+(y-x)*s+(z-x)*t
                if dep<out.get((i,j),99):out[i,j]=dep
    return out

def leaf(p,outward,side,tilt,size,j,t,young=False,base=None):
    # Real midrib crease and pointed, three-lobed blade. The stalk recedes
    # towards the stone. The tips lean out and downward.
    a=r(-.74,.74)
    lateral=add(mul(side,cos(a)),(0,0,sin(a)))
    up=add(mul(side,-sin(a)),(0,0,cos(a)))
    v=add(mul(outward,sin(tilt)),mul(up,-cos(tilt)))
    n=cross(lateral,v)
    if sum(x*y for x,y in zip(n,outward))<0:n=mul(n,-1)
    def pt(l,w,b):
        return add(p,mul(add(add(mul(v,l),mul(lateral,w)),mul(n,b)),size))
    if base is not None:
        wing=mul(lateral,.0026)
        face('苔根',[add(base,wing),sub(base,wing),sub(p,wing),add(p,wing)],t=.852)
    rib=pt(.34,0,.147)
    tip=pt(1.,.012,.066)
    key='岩上 · 新叶' if young else '岩上 · 碧叶' if j%4 else '岩上 · 阴叶'
    for s in (-1,1):
        root=pt(.022,.245*s,.044)
        shoulder=pt(.418,.484*s,-.02)
        inner=pt(.49,.268*s,.036)
        a0=(0,.5);a1=(.021,.5+s*.246);a2=(.412,.5+s*.48)
        am=(.34,.5);ai=(.487,.5+s*.281);az=(1,.5)
        face(key,[p,root,shoulder,rib],[a0,a1,a2,am],cols=[t*.79,t*.952,t,t*.94])
        face(key,[rib,shoulder,inner],[am,a2,ai],t=t*.961)
        face(key,[rib,inner,tip],[am,ai,az],cols=[t*.95,t*.978,t*1.064])

def curtains(axis):
    table=depth_map(axis)
    outward=(0,-1,0) if axis else (-1,0,0)
    side=(1,0,0) if axis else (0,1,0)
    # Larger planted cap to the left of the passage, with fewer creepers
    # on the right where most of the rock is hidden by the bamboo.
    if not axis:
        clusters=[(-4.91,-3.32,1.73,2.13,.97),(-3.91,-1.255,.801,1.26,1.38),
                  (-2.23,-.91,1.043,.789,1.04),(-1.27,.77,2.95,.252,1.16),
                  (.16,2.1,2.871,.718,1.08),(1.79,3.13,1.14,1.32,.911)]
    else:
        clusters=[(-3.28,-1.641,1.841,1.73,1.007),(-2.089,.631,1.162,1.603,1.32),
                  (.394,1.541,1.474,1.036,.923)]
    def pos(w,x,z):return (w,x,z) if axis else (x,w,z)
    for a,b,z0,amplitude,frequency in clusters:
        number=round((b-a)*10.2*frequency)
        for l in range(number):
            w=mix(a,b,(l+r(-.22,.44))/number)
            offset=r(0,tau)
            dep=0.
            start=0.
            for row in range(110,24,-1):
                dep=table.get((round(w*RES),row))
                if dep is not None and dep<(-2.9 if axis else -.53):
                    start=row/RES
                    break
            if start<z0:continue
            end=z0+amplitude*(.428+.288*sin(5.12*w+.4)+.228*cos(7.271*w+offset))+r(-.328,.473)
            if not axis and abs(w)<1.109:end=max(end,2.679+r(0,.381))
            last=pos(w,dep+.052,start-.147)
            # Smooth the depth changes like a vine hanging free below an
            # overhang. A new wall can support the lowest end again.
            bend=r(-.12,.138)
            reach=dep
            gain=r(.026,.146)
            tone=r(.78,1.134)
            for j,z in enumerate(seql(start+.096,end,max(3,ceil((start-end)/.092)))):
                u=w+.062*sin(.379*j+offset)+.036*sin(j*.91)+bend*min(1,j*.139)
                if z<2.689 and not axis and abs(u)<1.047:break
                i=round(u*RES);k=round(z*RES)
                near=[table[ii,kk] for ii,kk in ((i,k),(i+1,k),(i-1,k),(i,k+1),(i,k-1)) if (ii,kk) in table]
                if j>3 and (not near or min(near)>(-2.735 if axis else -.276)):break
                wall=min(near) if near else reach
                reach=min(reach+.041,wall)
                p=pos(u,reach-gain-.028*sin(j*.73+offset),z)
                tube('苔根',last,p,.0047,.0035,3,r(.618,.977))
                for s in (-1,1):
                    if r(0.,1.)<.091:continue
                    q=add(add(p,mul(side,s*r(.004,.078))),mul(outward,r(.008,.071)))
                    q=add(q,(0,0,r(-.031,.047)))
                    leaf(q,outward,side,r(.196,.983),r(.122,.216),j+l,tone*r(.83,1.112),r(0,1)<(.259 if z<end+.278 else .052),p)
                last=p

def small_tiles():
    # Square paving visible at the opening. Keep the same corridor width
    # and let the brown threshold and the first tall stair read separately.
    box('阴缝',-4.413,0,.169,2.202,2.076,.004)
    for i in range(11):
        for j in range(10):
            rect('岩上 · 浅砖',-5.414+.2*i,-.9333+j*.2074,.193,.2,.1742,r(.872,1.024))
    step(-4.413,0,2.199,2.071,.174)


def crown():
    # Sweep from mossy cap stones into the curtains, particularly around
    # the edge visible between the pond and the six-sided pavilion.
    table=depth_map(2)
    for i,((u,v),dep) in enumerate(table.items()):
        x=u/RES
        y=v/RES
        h=-dep
        if h<3.041 or x>.78:continue
        if x< -2.783 and y< -4.228:continue
        density=.20 if x<-.2 else .091
        if h>4.02:density+=.179
        if r(0.,1.)>density*(.991+.312*sin(4.483*x+3.68*y)):continue
        p=(x,y,h+.008)
        ang=r(0,tau)
        n=(cos(ang),sin(ang),0.)
        s=(-sin(ang),cos(ang),0.)
        q=add(p,(r(-.046,.071),r(-.045,.063),r(.068,.176)))
        leaf(q,n,s,r(.734,1.649),r(.151,.244),i,r(.761,1.115),i%11==3,p)
        if i%18==0:
            place('花灌木0',x,y,h-.117,ang,(r(.214,.456),r(.237,.488),r(.176,.305)),.83)

def spray(name,wide):
    with group(name,BUSH,asset=True):
        for layer in range(3):
            a=2.09*layer+r(-.356,.256)
            mid=(0,0,0)
            for j in range(6):
                end=(mid[0]+r(.074,.102)*cos(a),mid[1]+r(.082,.123)*sin(a),
                     mid[2]+(.071-.014*j if wide else .047-.031*j))
                tube('岩上 · 竹节' if not wide else '树梢',mid,end,.0047-.00049*j,.004-.0005*j,3,.791)
                for sign in (-1,1):
                    ang=a+sign*r(.463,1.318)
                    l=r(.08,.166) if wide else r(.198,.343)
                    k='老叶' if wide else '岩上 · 细竹'
                    if j>3 and r(0,1)<.37:k='嫩叶'
                    p=mixv(mid,end,r(.357,.991))
                    along=(cos(ang),sin(ang),r(-.29,.649)-.088*j)
                    side=mul((-sin(ang),cos(ang),r(-1.04,1.42)),l*(.186 if wide else .069))
                    q=add(p,mul(along,l))
                    q=add(q,(0,0,-l*(.117 if wide else .414)))
                    rib=add(mixv(p,q,.409),(0,0,l*(.074 if wide else .167)))
                    shade=r(.721,1.091)
                    for s in (-1,1):
                        reach=add(add(rib,mul(side,s)),(0,0,-.047*l))
                        face(k,[p,reach,q,rib],[(0,.5),(.417,.48*s+.5),(1.,.5),(.414,.5)],shade)
                mid=end

def narrow_leaves():
    # The thicket stays between the mouth of the grotto and the path to
    # the south stair. Its thin branches bend over, clear of the tile strip.
    for idx in range(39):
        x=r(-3.542,-2.527);y=r(1.439,3.391)
        x=max(x,-3.938+.482*y)
        base=(x,y,.104)
        a=r(0,tau)
        lean=r(.087,.339)
        span=r(2.126,3.984)
        p=base
        for j in range(1,13):
            h=j/12.
            d=lean*span*(h**1.47)
            q=add(base,(d*cos(a),d*sin(a),span*h-.106*d**2))
            radius=.0174-.0125*h
            tube('岩上 · 竹节',p,q,radius+.001,radius,5,.609+.324*h)
            tube('岩上 · 竹节',p,mixv(p,q,.051),radius+.003,radius+.002,5,.98)
            if j>=4 and r(0.,1.)>.213:
                s=r(.773,1.343)
                place('新竹侧枝'+str((j+idx)%4),*q,r(-pi,pi),s,r(.732,1.025))
            p=q
    for j in range(19):
        y=r(1.473,3.673)
        x=max(r(-3.19,-2.19),-3.89+.442*y)
        place('花灌木1',x,y,.078,r(0,tau),(1.176,1.197,r(1.281,1.985)),r(.73,.94))

def flowering_tree():
    # The autumn fruit in the reference only identifies the tree. In this
    # spring study it carries short glossy blades and bare new twigs.
    root=(-4.268,-3.98,.076)
    solid(root[0],root[1],.356,.368,'trunk')
    for j in range(7):
        a=j*2.394+r(-.48,.62)
        q=add(root,(r(-.243,.24),r(-.326,.216),.762))
        tube('树皮',root,q,.075,.046,7,.873)
        h=r(2.221,3.493)
        reach=r(.667,1.312)
        for m in range(5):
            ang=a+.263*sin(3.614*m)
            p=add(q,(cos(ang)*reach/5,sin(ang)*reach/5,r(-.096,.064)+h/5-.039*m))
            tube('树皮',q,p,.047-.0081*m,.039-.0081*m,6,.913)
            for t in (-1,1):
                az=ang+t*r(.538,1.441)
                u=mixv(q,p,r(.348,.991))
                for i in range(3):
                    v=add(u,(cos(az)*r(.144,.298),sin(az)*r(.124,.264),r(.046,.33)-.058*i))
                    tube('树梢',u,v,.014-.0041*i,.01-.0041*i,4,.91)
                    place('石榴嫩梢'+str((i+j*m)%3),*v,az+r(-.471,.658),r(.714,1.248),r(.796,1.082))
                    u=v
            q=p
    from south_pool import slab
    for x,y,h,a,b,c in [(-3.209,-2.27,.097,.446,.459,.417),(-3.1,-2.383,.484,.627,.463,.493),
                       (-3.249,-2.286,.907,.482,.443,.395),(-3.378,-2.326,1.268,.789,.714,.347)]:
        slab(x,y,h,a,b,c,-.099,'叠石青灰',1.214,16,4)
    solid(-3.264,-2.291,1.327,1.069,'rock')
    for i in range(27):
        x=r(-4.549,-3.376)
        y=r(-5.193,-1.541)
        place('花灌木'+str(i%2),x,y,.079,r(-pi,pi),(r(.739,1.25),r(.789,1.358),r(.621,1.112)),r(.786,1.))
    for i in range(19):
        x,y=r(-4.099,-3.229),r(4.337,6.837)
        place('花灌木1',x,y,.084,r(-pi,pi),(r(.559,.966),r(.685,.916),r(.378,.768)),r(.78,.957))
    for i in range(38):
        place('草坪簇'+str(i%3),r(-4.63,-3.419),r(-4.752,-1.217),.102,r(-pi,pi),r(.632,1.414))

def build():
    for j in range(4):spray('新竹侧枝'+str(j),False)
    for j in range(3):spray('石榴嫩梢'+str(j),True)
    origin=P(*FEATURES['N9'][1:3])
    with assembly('N9'):
        with group('北院 · 藤萝和洞前方砖',GREEN,*origin):
            small_tiles()
            curtains(0)
            curtains(1)
            crown()
        with group('北院 · 山石前的石榴和竹丛',BUSH,*origin):
            narrow_leaves()
            flowering_tree()
