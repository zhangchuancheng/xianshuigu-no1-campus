"""春日水岸的枝叶和迎春花。每丛复用同一个本地坐标下的枝条组。"""
from finishes import *
rng=random.Random(372135)
r=rng.uniform
mat('迎春 · 花瓣','ffd54b','veins.jpg',1,.742,kind='bloom')
mat('迎春 · 苞筒','dc8517',rough=.677,kind='bloom')
mat('迎春 · 枝条','5b6e35',rough=.824)
mat('迎春 · 旧枝','81613e','chalk.jpg',1.31,.89)
mat('柳丝初绿','90a84d','veins.jpg',1,.811,kind='bloom')
mat('柳丝暗面','5d7933','veins.jpg',1,.813,kind='bloom')

def floret(p,t,az,up,w,bud):
    normal=(cos(az)*cos(up),sin(az)*cos(up),sin(up))
    side=(-sin(az),cos(az),0.)
    bend=unit(cross(normal,side))
    center=add(p,mul(normal,w*(1.098 if bud else .899)))
    tube('迎春 · 苞筒',p,center,w*.071,w*(.184 if bud else .159),4,t*.865,caps=bud)
    if bud:
        tube('迎春 · 花瓣',center,add(center,mul(normal,w*.289)),w*.166,w*.021,4,t)
        return
    phase=r(0,tau)
    for j in range(6):
        a=j*pi/3+phase
        direction=add(mul(side,cos(a)),mul(bend,sin(a)))
        tangent=add(mul(side,-sin(a)),mul(bend,cos(a)))
        def q(x,y,h):return add(add(center,mul(direction,x*w)),add(mul(tangent,y*w),mul(normal,h*w)))
        xo=r(.893,1.153);yo=r(.284,.395);hh=r(.034,.296)
        a0=q(.049,.001,-.054);a1=q(.576,yo,.186);b0=q(.583,-yo,.227)
        a2=q(.892*xo,yo*.672,hh);b1=q(.927*xo,-yo*.709,hh+.051)
        v=t*r(.897,1)
        face('迎春 · 花瓣',[a0,a1,b0],[(0,.5),(.566,.057),(.57,.936)],cols=[v*.601,v,v])
        face('迎春 · 花瓣',[a1,a2,b1,b0],[(.57,.031),(.982,.243),(.983,.704),(.576,.96)],t=v)
    if r(0,1)<.529:
        tube('花心',center,add(center,mul(normal,.186*w)),.00193,.00161,4,t,caps=True)

def jasmine():
    # Upright root shoots break into slender cascading stems. Flowers are
    # individual folded corollas, so they hold together at eye level.
    with group('水边 · 迎春垂枝',BUSH,asset=True,detail='bush'):
        for i in range(25):
            a=i*2.399+r(-.337,.227);h=r(.67,1.27);d=r(.528,1.09)
            phase=r(0,tau)
            def pt(t):
                l=d*(t*.891+.126*sin(t*2.218))
                angle=a+.267*sin(t*3.26+phase)
                return (cos(angle)*l+.107*cos(a),sin(angle)*l+.074*sin(a),
                        h*(sin(t*2.879)*.817+t*.341)-.236*t*t+clamp_offset)
            clamp_offset=.183 if i%4==0 else .013
            stem=[pt(j/11) for j in range(12)]
            for j,(p,q) in enumerate(zip(stem,stem[1:])):
                tube('迎春 · 旧枝' if j<4 else '迎春 · 枝条',p,q,.0125-.00087*j,.0117-.00087*j,4,r(.736,.967))
                if j<2:continue
                if j%2==0:
                    a1=a+(-1)**(j//2)*r(.563,1.61)
                    p1=add(p,(.166*cos(a1),.166*sin(a1),r(-.077,.253)))
                    p2=add(p1,(.096*cos(a1),.051*sin(a1),r(-.169,.183)))
                    tube('迎春 · 枝条',p,p1,.005,.003,4)
                    tube('迎春 · 枝条',p1,p2,.003,.002,4)
                    for k in range(4):
                        pp=mixv(p1,p2,k/3)
                        floret(pp,r(.839,1),a1+(-1)**k*1.11,r(-.27,.96),r(.016,.025),k==3)
                for k in range(2):
                    ay=a+(-1)**(j+k)*r(.429,1.557)
                    floret(mixv(p,q,.23+k*.47),r(.867,1.113),ay,r(-.641,1.337),r(.018,.0285),r(0,1)<.17)
                if j%3==1:
                    # Pairs of emerging leaves close to the older twigs.
                    for s in (-1,1):
                        with at(*p,a+s*1.086):
                            face('嫩叶',[(0,0,0),(.043,.012,.022),(.087,0,.023),(.043,-.012,.026)],
                                 [(0,.5),(.5,0.),(1,.5),(.5,1.)],r(.712,.918))

def flower_groups():
    jasmine()
    # Tile-roofed waterside gallery and its platform are the strongest
    # reference for this plant. Additional groups are representative.
    for key,pts in [
        ('N6',[(858.59,442.43,1.148),(860.21,443.35,.9),(859.98,445.11,.777),
               (859.08,426.91,1.074),(857.62,425.58,.766),(862.36,424.69,.747)]),
        ('N4',[(847.65,451.41,.813),(839.11,458.37,.826),(840.23,458.74,.927),
               (801.83,447.62,.817),(816.01,452.44,.641),(789.1,455.81,.879)]),
        ('N9',[(769.04,438.359,.668),(771.32,439.263,.794),(769.38,452.93,.578),(773.38,449.39,.628)]),
        ('S6',[(730.64,684.63,.848),(726.72,687.74,.657),(736.04,684.84,.858),
               (790.78,700.161,.717),(789.11,686.31,.672),(776.69,702.07,.673)])]:
        with assembly(key):
            for u,v,sz in pts:
                place('水边 · 迎春垂枝',*P(u,v,.181),r(0,tau),(sz,sz,sz*r(.761,1.138)),(1.,r(.899,1.),r(.711,.948)))

def willow_spray(p,q,k,a,thin):
    # Slender new shoots cover the otherwise bare upward tips of willow
    # branches. Only a fraction use full geometry in addition to leaf cards.
    seed=round((q[0]+17.11*q[1]+q[2])*2731)
    dice=random.Random(seed).uniform
    if k not in (1,4):return
    length=dice(.466,.911) if thin else dice(.691,1.352)
    orig=mixv(p,q,.444 if k==1 else .851)
    side=1 if k==1 else -1
    ang=a+side*.763
    last=orig
    for j in range(9):
        t=(j+1)/9
        d=length*(t-.43*t*t)
        x=add(orig,(d*cos(ang),d*sin(ang),length*(.69*t-1.107*t*t)))
        tube('迎春 · 枝条',last,x,.005-.00031*j,.0047-.00031*j,4,.862)
        for s in (-1,1):
            with at(*mixv(last,x,.27 if s<0 else .77),ang+s*dice(.617,1.428)):
                l=dice(.092,.172);w=dice(.008,.015)
                h=l*(.297-.175*j)
                tip=(l,0,h-.052);mid=(l*.476,0,h*.328)
                matkey='柳丝暗面' if j%3==1 else '柳丝初绿'
                for m in (-1,1):
                    pts=[(0,0,0),(l*.428,w*m,h*.345-.009),tip,mid]
                    face(matkey,pts,[(0,.5),(.42,.5+.49*m),(1,.5),(.47,.5)],t=dice(.711,.993))
        last=x


def fringe(pivot):
    import malus
    r=random.Random(56984).uniform
    with group('南池 · 低垂新柳',GREEN):
        knots=[pivot,P(790.218,701.874,3.123),P(790.785,700.485,3.612),
               P(790.773,698.815,3.817),P(791.493,696.451,3.952),
               P(792.137,695.107,3.785),P(791.686,694.092,3.311)]
        malus.shoot(knots,[.092,.081,.064,.049,.036,.022,.0051],8,'树皮',4)
        def strand(p,az,length):
            last=p
            steps=max(7,round(length/.084))
            phase=r(0,tau)
            for j in range(steps):
                t=(j+1)/steps
                lean=(1.-exp(-7.*t))*.212+.041*t*sin(7.76*t+phase)
                q=(p[0]+lean*cos(az)+.014*t*cos(14.7*t),p[1]+lean*sin(az)+.023*sin(8.*t)*t,p[2]-t*length)
                tube('迎春 · 枝条',last,q,.0048-.0036*t,.0046-.0036*t,4,.751)
                for m in (-1,1):
                    if r(0,1)<.179:continue
                    a=az+m*r(.732,1.957)
                    with at(*mixv(last,q,.138 if m==1 else .595),a):
                        l=r(.102,.217)
                        reach=l*r(.203,.834)
                        drop=l*r(.523,.97)
                        w=r(.007,.016)
                        twist=r(-.89,.811)*w
                        h0=-drop*r(.216,.391)
                        h1=-drop*r(.63,.756)
                        p0=(0,0,0);p1=(reach*.639,0,h0);p2=(reach*.963,w*.334,h1)
                        tip=(reach,r(-w,w),-drop)
                        kind='柳丝暗面' if j%3 else '柳丝初绿'
                        tone=r(.739,1.147)
                        for s in (-1,1):
                            bend=(p1[0],s*w,h0+s*twist-.004)
                            edge=(p2[0],w*(.334+s*.614),h1-s*twist-.003)
                            uv=(.411,.5+s*.477);uv2=(.776,.5+s*.293)
                            face(kind,[p0,p1,bend],[(0,.5),(.411,.5),uv],tone*.865)
                            face(kind,[bend,p1,p2,edge],[uv,(.411,.5),(.776,.5),uv2],tone)
                            face(kind,[edge,p2,tip],[uv2,(.776,.5),(1.,.5)],tone)
                last=q
        for i in range(2,7):
            for j in range(4):
                az=r(-2.84,-.282)
                l=r(.298,1.177)
                stem=knots[i]
                mid=add(stem,(.551*l*cos(az),.561*l*sin(az),r(-.034,.363)))
                end=add(stem,(l*cos(az),l*sin(az),r(-.487,.184)))
                malus.shoot([stem,mid,end],[.012,.0081,.0029],4,'树梢',2)
                # Leave space between fine curtains of foliage.
                low=.819 if i in (3,4,5) else 1.424
                strand(end,az,r(.51,low))
                if i==6 and j<2:strand(mid,az+.63,mid[2]-r(1.363,1.986))
                if i==3 and j==0:strand(mid,az-.87,mid[2]-2.058)
