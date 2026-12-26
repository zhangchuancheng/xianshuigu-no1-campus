"""池岸、叠石、过水小桥与长廊木雕。"""
from finishes import *
from grounds import smooth
dice=random.Random(8124)
r=dice.uniform
mat('叠石','d2d8dc','rock_face_03.jpg',2.3,.76,norm=.57)
mat('层石','b4cfe4','rock_face_03.jpg',1.83,.759,norm=.544)
mat('湿石','b1b8af','rock_face_03.jpg',1.78,.52,norm=.45)
mat('湖石','e5ebed','rock_boulder_dry.jpg',1.92,.83,norm=.53)
mat('卵石','e6dbc2','rock_boulder_dry.jpg',.483,.87,norm=.32)
mat('花岗踏步','817975','granite.jpg',1.05,.74)
mat('汉白玉','efece1','granite.jpg',1.72,.61)
mat('雕花','f7f4ea','granite.jpg',1.61,.582)
mat('石刻','e2bd90','rock_boulder_dry.jpg',2.2,.75,norm=.328)
mat('池边小径','ac997f','granite.jpg',1.926,.68)
mat('水花','d2e7dc',rough=.24,kind='spray')
mat('苔根','60713f','grass_path_2.jpg',1.83,.891)

def rock(x,y,z,rx,ry,rz,a=0,col='湖石',t=1,n=10):
    # Fractured limestone, with a preferred bedding direction. The edge faces
    # share world-scale UV coordinates and a darker band at the waterline.
    with at(x,y,z,a):
        rings=[]
        phi=[tau*(i+r(-.277,.277))/n for i in range(n)]
        radius=[r(.77,1.16) for _ in phi]
        tilt=r(-.13,.14);yaw=r(-.13,.14);pitch=r(-.08,.22)
        lean=r(-.26,.26)
        sides=r(.91,1.11)
        profile=[(-.162,.77),(.095,.961),(.317,1.038),(.43,.98),(.733,1.02),(.914,.9),(1.,.614)]
        # Beds weather at different rates. Let narrow darker courses
        # recess beneath longer slabs on the main garden rockery.
        if col=='层石' and rz>.46:
            lith=random.Random(round(abs(x*113+y*97+a*941+rz*314)))
            steps=max(3,int(4*rz)+1)
            profile=[(-.124,.805)]
            cuts=[0]+[(j+lith.uniform(-.349,.343))/steps for j in range(1,steps)]+[1]
            for base,top in zip(cuts,cuts[1:]):
                depth=lith.uniform(.867,1.07)-.053*base
                profile.extend([(base,depth*lith.uniform(.797,.932)),(mix(base,top,.064),depth),
                                (mix(base,top,.78),depth*lith.uniform(.883,1.053)),(mix(base,top,.921),.927*depth)])
            profile.append((1.,.643))
            pitch*=.573;tilt*=.533
        if rz<.36:profile=[(-.16,.77),(.27,.976),(.7,1.),(.97,.742)]
        for h,w in profile:
            ring=[]
            for j,az in enumerate(phi):
                def flatten(x):return copysign(abs(x)**.71,x)
                dx=flatten(cos(az))*radius[j];dy=flatten(sin(az))*radius[j]
                z0=h+pitch*dx*.68+tilt*dy+r(-.032,.037)*(.351 if col=='层石' else 1.)
                m=w*r(.954,1.023)
                if col=='层石':
                    m*=1.+.055*sin(j*6.51+h*11.1)+.04*cos(j*2.1+h*43.1)
                ring.append((rx*(m*dx+h*lean),ry*(m*dy+h*yaw),rz*z0))
            rings.append(ring)
        top=add((rx*lean,ry*yaw,rz*1.04),(r(-.08,.08)*rx,r(-.08,.08)*ry,0.))
        base=t*r(.854,1)
        for j in range(n):
            k=(j+1)%n
            brightness=r(.891,1.)*base
            for i in range(len(profile)-1):
                p,q=rings[i],rings[i+1]
                tile=mats[col]['tile']
                def tex(u):return ((u[0]*.72+u[1]*.79+u[2]*.1)/tile,(u[2]*1.28+u[0]*.116)/tile)
                pts=[p[k],p[j],q[j],q[k]]
                uv=[tex(u) for u in pts]
                rad=.69+.31*i/(len(profile)-1.)
                if col=='叠石' and i==2:rad*=.703
                if col=='层石' and rz>.46:
                    rad*=(.802,.752,1.047,.926)[i%4]
                    if j%5==2:rad*=.913
                face(col,pts,uv,cols=[brightness*rad,brightness*rad,brightness*rad*1.08,brightness*rad*1.08])
            cap=[top,rings[-1][k],rings[-1][j]]
            face(col,cap,[(u[0]*.501,u[1]*.501) for u in cap],base)
            face(col,[(0,0,rz*-.17),rings[0][j],rings[0][k]],t=.57*base)

def boulders():
    for u,v,b,h in [(845.74,454.84,1.06,.823),(830.7,458,1.034,.839),(781.55,434.93,1.19,.614),
                    (785,420,1.21,.92),(821.3,419.15,1.13,.64),(852.6,448.1,.937,.59)]:
        with at(*P(u,v,.117)):
            solid(0,0,b*1.64,b*1.55,'rock')
            layers=3 if h>1.58 else 2
            k=r(-.27,.27)
            for j in range(layers):
                az=j*2.14;f=1.02-j*.137
                rock(b*r(-.104,.118),b*(j/layers)*k,h*j/layers,b*f,b*r(.66,.83)*f,h/layers*1.13,r(-.412,.41),'叠石',1.08,11)
            for j in range(6):
                az=j*1.17
                rock(.91*b*cos(az),.728*b*sin(az),0,b*r(.24,.52),b*r(.23,.449),h*r(.188,.719),az,'湖石')

    for u,v,w,d,h,a in [(785.69,449.24,1.047,.497,.33,.411),(786.73,450.01,.896,.743,.611,-.29),
                         (785.68,451.86,1.16,.842,.81,.27),(786.2,452.12,.828,.65,1.03,.47),
                         (855.23,448.11,.95,.756,.517,.14)]:
        rock(*P(u,v,.129),w,d,h,a,'叠石',1.,11)
        if h>.39:solid(X(u),Y(v),w*1.31,d*1.2,'rock')

def marker():
    # The north face of the pond has a weathered tan slab. Its readable face
    # stays planar; only the outer contour is broken.
    with group('池边石刻 · 上善若水',GREEN,*P(738.37,682.71),-.617):
        s=[(-.32,-.99,.645),(.345,-.817,.82),(.563,-.98,.62),(.849,-.914,.682),
           (1.36,-.942,.761),(1.63,-1.164,.68),(1.931,-1.12,.63),(2.145,-.881,.673),
           (2.437,-.933,.724),(2.907,-.564,.775),(3.173,-.596,.652),(3.54,-.348,.699),
           (3.748,-.315,.781),(3.934,.302,.79),(4.136,.641,.791)]
        rings=[]
        for h,l,u in s:
            pts=[(l+.131,.407),(u-.098,.407),(u,.253),(u-.074,-.167),(u-.166,-.391),
                 (l+.24,-.372),(l+.014,-.19),(l,.133)]
            rings.append([(x,y,h) for x,y in pts])
        for k,(p,q) in enumerate(zip(rings,rings[1:])):
            for j in range(len(p)):
                i=(j+1)%len(p)
                pts=[p[j],p[i],q[i],q[j]]
                uv=[((a+.45*b)*.69,c*.433) for a,b,c in pts]
                face('碑面' if j==0 else '石刻',pts,uv,t=1. if j==0 else r(.83,1.04))
        for j in range(1,7):face('石刻',[rings[-1][0],rings[-1][j],rings[-1][j+1]])
        # Converging chisel marks along the shoulder.
        for j in [1,5,7,9,11]:
            z,x,x1=s[j]
            tube('勒脚',(x+.131,.41,z),(x+r(.154,.309),.409,z+r(-.03,.064)),.008,.001,4,.847)
        for j,c in enumerate('上善若水厚德载物'):
            sign(c,.35,.339,.126,.407,3.206-j*.347-(.131 if j>3 else 0),'green','kai',.0062)
        solid(-.117,0,1.83,.934,'rock')
        for x in [-.915,-.568,.615,.912]:
            rock(x,.311,.143,r(.309,.567),r(.311,.46),r(.23,.578),r(-1.,1.),'湖石')
            place('花灌木1',x,.433,.117,r(0,tau),r(.553,.891))


def craft():
    with group('小桥 · 云纹望柱',GREEN,asset=True):
        col('汉白玉',0,0,-.042,.133,.061,24,r2=.159)
        col('雕花',0,0,.019,.159,.035,24,r2=.128)
        col('汉白玉',0,0,.054,.117,.198,24)
        col('雕花',0,0,.252,.12,.019,24,r2=.139)
        col('汉白玉',0,0,.271,.14,.026,24,r2=.116)
        for j in range(8):
            with at(a=j*pi/4):
                coords=[]
                for k in range(20):
                    v=k/19;phi=tau*1.31*v;x=.046*cos(phi)*v
                    coords.append((x,sqrt(.118**2-x*x),.154+.064*sin(phi)*v))
                chain('雕花',coords,.0082,4)
                oval('雕花',.029,.115,.204,.016,.008,.011,.903,6,4)
    with group('小桥 · 栏板卷草',GREEN,asset=True):
        # Relief in the recessed square panels below the handrail.
        for j in range(2):
            y=(-1)**j*.059
            for side in [-1,1]:
                pts=[]
                for n in range(22):
                    t=n/21
                    a=1.52*t*tau+.2
                    pts.append((side*(.157+.116*t*cos(a)),y,.123+.091*sin(a)*t))
                chain('雕花',pts,.012,5)
            for s in [-1,1]:
                tube('雕花',(-.31,y,.122+s*.105),(.31,y,.122+s*.105),.012,N=5)
            for s in [-1,1]:
                tube('雕花',(.304*s,y,.014),(.304*s,y,.231),.012,N=5)
                tube('雕花',(.313*s,y,.016),(.346*s,y,.214),.01,N=4)
            oval('雕花',0,y,.123,.037,.021,.066,1,7,4)
    with group('花窗 · 金漆缠枝',GREEN,asset=True):
        for side in [-1,1]:
            coords=[]
            for j in range(32):
                t=j/31
                a=tau*1.459*t+.32
                coords.append((side*(.115+.135*t*cos(a)),0,.053*sin(a)*t))
            chain('老金',coords,.0077,4)
        for t in [-1,0,1]:
            pos=(.1*t,0,-.026)
            tube('老金',pos,(.125*t,0,.014),.019,.005,6)
    for index in range(3):
        with group('卵石滩 '+str(index),GREEN,asset=True,detail='bank'):
            for j in range(47):
                x,y=r(-.469,.472),r(-.169,.17);h=r(.015,.051);w=r(.017,.061)
                oval('卵石',x,y,0.013,w,w*r(.54,1.13),h*r(.55,.82),r(.66,1.),5,3)
def shore(outline):
    for j,p in enumerate(outline):
        q=outline[(j+1)%len(outline)]
        x,y=mixv(p,q,.5)
        if abs(x-X(810))<1.978:continue
        if x>X(854) and Y(426)<y<Y(443):continue
        if X(787.6)<x<X(801.8) and y>Y(445):continue
        dist1=dist(p,q)
        a=atan2(q[1]-p[1],q[0]-p[0])
        with at(x,y,0,a):
            box('卵石',0,0,.101,dist1+.21,1.384,.108,r(.79,1))
            t=round(dist1/.98)
            for i in range(max(1,t)):
                place('卵石滩 '+str(j%3),dist1*((i+.5)/max(1,t)-.5),.349,.202,r(-.146,.146),(dist1/max(1,t)*1.31,1.513,1.))
            if j%3==0:
                for s in [-1,1]:
                    rock(dist1*s*.241,r(-.428,-.078),.115,r(.22,.497),r(.317,.61),r(.114,.36),r(-.5,.479),'湿石',1,8)
    # Stepping stones follow the grassy edge, with a gap for the bridge landing.
    path=smooth([P(u,v)[:2] for u,v in [(789,456),(800,455),(810,453),(818,457),(824,463),(831,468),(842,467),(851,464)]],2)
    t=0.
    for p,q in zip(path,path[1:]):
        le=dist(p,q)
        while t<le:
            x,y=mixv(p,q,t/le)
            if abs(x-X(810))>1.415:
                with at(x,y,0,atan2(q[1]-p[1],q[0]-p[0])+r(-.057,.061)):
                    box('池边小径',0,0,.081,.51,.816,.082,r(.823,1.03))
                    step(0,0,.54,.823,.164)
            t+=.673
        t-=le

def flat_span(x,y,L,width,h,bays,columns=False):
    """Pale beam bridge with low square posts. Local y runs across the pond."""
    with at(*P(x,y)):
        box('池边小径',0,0,h-.237,width+.118,L-.051,.193,base=True)
        for j in range(2*bays):
            v=L*((j+.5)/(bays*2)-.5)
            box('雕花',0,v,h-.068,width+.077,L/(bays*2)-.01,.067,.817 if j%3 else .85,base=True)
        step(0,0,width+.059,L+.012,h)
        for s in (-1,1):
            n=3 if h>.443 else 2
            for j in range(1,n+1):
                z=mix(h,.154,j/(n+1))
                d=s*(L/2+.346*(j-.5))
                box('基石',0,d,.084,width+.226,.349,z-.094,.843)
                box('石灰',0,d,z-.047,width+.229,.353,.048,.901,base=True)
                step(0,d,width+.221,.356,z)
        for j in range(bays+1):
            v=-L/2+L*j/bays
            if j%2==0 or j==bays:
                box('石阶青砖',0,v,.065,width-.149,.312,h-.219,.772)
                box('石灰',0,v,h-.294,width-.03,.458,.08,.769,base=True)
            for s in (-1,1):
                u=s*(width/2-.134)
                box('基石',u,v,h-.123,.247,.248,.731,base=True)
                box('石灰',u,v,h+.512,.294,.291,.237,base=True)
                box('雕花',u,v,h+.756,.226,.228,.034,base=True)
                for side in (-1,1):
                    box('勒脚',u+side*.151,v,h+.576,.012,.12,.108,.663)
                    box('汉白玉',u+side*.162,v,h+.59,.027,.102,.083,.812)
                if j<bays:
                    cy=v+.5*L/bays
                    box('基石',u,cy,h-.019,.175,L/bays,.126,.849)
                    box('雕花',u,cy,h+.362,.143,L/bays,.175,.898,base=True)
                    box('汉白玉',u,cy,h+.53,.177,L/bays,.058,base=True)
                    if not columns:
                        for r0 in (-.22,.22):
                            box('基石',u,cy+r0*L/bays,h+.089,.109,.118,.28,.824)
        for s in (-1,1):solid(s*(width/2-.134),0,.212,L+.152,'bridge')

def low_bridge():
    # The short trellis leaves the southern half open to the sky.
    with group('北院 · 平桥与木廊架',GREEN):
        flat_span(810,433.55,14.953,2.965,.517,8,True)
        with at(*P(810,425.15)):
            for s in (-1,1):
                for v in (-3.734,0,3.734):
                    x=s*1.372
                    box('石阶青砖',x,v,.205,.303,.312,.508,base=True)
                    col('黑木',x,v,.631,.123,2.938,12)
                    col('铜',x,v,.773,.138,.083,12)
                    for sign0 in (-1,1):
                        tube('黑木',(x,v,2.926),(x,v+sign0*.439,3.396),.065,N=6)
                    box('髹漆木座',x,v,3.254,.426,.423,.141,base=True)
                box('髹漆木座',1.37*s,0,3.384,.164,8.642,.196,base=True)
            for i in range(23):
                y=(i-11)*.386
                box('黑木',0,y,3.58,3.989,.091,.144,.824,base=True)
                for s in (-1,1):
                    box('亭柱栗漆',1.944*s,y,3.518,.211,.09,.105)
            for x in (-1.72,-.883,0,.883,1.72):
                box('髹漆木座',x,0,3.704,.054,8.81,.067)

