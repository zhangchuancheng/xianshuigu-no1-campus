"""球场一侧探向路面的槐枝。长枝、折扇状复叶、花萼和未开的白色花苞各有实际厚度。"""
from finishes import *
import groves as g
import hanging,malus

mat('槐苞','fffdee',rough=.746,kind='bloom')
mat('槐萼','a6b957',rough=.833,kind='bloom')
mat('槐花梗','758b3d',rough=.864)

def oval_bud(p,az,length,lean,open_ratio,shade,detail=5):
    d,u,v=malus.basis(az,lean)
    pt=malus.rotate(p,d,u,v)
    prior=None
    for n,(t,w,h) in enumerate([(0.,.051,0.),(.213,.148,.027),(.545,.287,-.011),
                                 (.871,.229,-.074),(1.024,.021,-.173)]):
        wd=w*(.977+open_ratio*.307)
        ring=[pt(t*length,wd*length*cos(r),length*(h+wd*.925*sin(r))) for r in seql(0,tau,detail+1)]
        if prior:
            for j in range(detail):
                face('槐萼' if n==1 else '槐苞',[prior[j],ring[j],ring[j+1],prior[j+1]],t=shade*(.94+.05*sin(j*1.887)))
        prior=ring
    if open_ratio>.281:
        base=pt(.198*length,0.,.036*length)
        point=pt(.92*length,0.,(.209+.381*open_ratio)*length)
        for sign in (-1,1):
            b=pt(.56*length,.352*length*sign,.318*length)
            edge=pt(.808*length,.352*length*sign,(.294+.267*open_ratio)*length)
            face('槐瓣',[base,b,edge,point],t=shade)
            face('白蕊',[base,b,pt(.721*length,.386*length*sign,-.065*length),
                         pt(.968*length,.139*length*sign,-.14*length)],t=shade)

def pendant(origin,length,rot,n,rng,hero=False):
    R=rng.uniform
    side=R(-.23,.21)
    curvature=R(.038,.137)
    last=origin
    for j in range(n):
        t=.07+.919*j/(n-1)
        drift=length*t*(side+curvature*sin(rot+5.*t))
        new=add(origin,(drift*cos(rot),drift*sin(rot),-length*t))
        tube('槐花梗',last,new,.00226*(1.1-.617*t),.00197*(1.061-.671*t),3)
        az=rot+j*2.39996+R(-.275,.286)
        l=R(.028,.037)*(.827+.211*sin(1.817+t*2.203))
        lean=-.16-.76*t+R(-.176,.121)
        p=add(new,mul(g.axis(az,lean),R(.387,.674)*l))
        tube('槐萼',new,p,.00198,.00142,3)
        if hero and t<.62:hanging.blossom(p,az,l,1.021-t)
        else:oval_bud(p,az,l,lean-.32,max(.0,.967-1.423*t),R(.938,1),6 if hero else 4)
        last=new

def terminal(j):
    rng=random.Random(11103+j*562)
    R=rng.uniform
    material='槐花 · 低垂新梢'+str(j)
    with group(material,TREE,asset=True,detail='flowering'):
        base=(0,0,0)
        for k in range(3):
            a=j*1.73+k*2.11
            p=mul(g.axis(a,R(-.567,-.136)),R(.133,.236))
            tube('细枝',base,p,.00326,.00168,4)
            length=R(.144,.259)
            pendant(p,length,a,rng.randint(14,20),rng,k==0)
            if k==2 and j%2:
                pendant(mixv(base,p,.306),length*.754,a+.418,13,rng,False)
            hanging.pinnate(mixv(base,p,.655),a+.181,R(-.137,.775),R(.179,.324),R(.887,1.164))
            if k==0:hanging.pinnate(mixv(base,p,.331),a-.531,R(-.375,.117),R(.139,.244),.984)
    return material

def stem(j):
    rng=random.Random(25025*7+j*21)
    R=rng.uniform
    name='槐荫 · 球场上方斜枝'+str(j+1)
    anchors=[]
    with group(name,TREE,asset=True,detail='shadebranch'):
        spine=[(.0,.0,.0)]
        length=R(6.439,7.078)
        drift=R(-.492,.623)
        for t in seql(.0,1.,15)[1:]:
            spine.append((length*t,drift*t+R(-.121,.124)+.23*sin(t*6.17),
                          1.277*(1-(1-t)**4)+.581*sin(3.964*t)+R(-.103,.114)))
        malus.shoot(spine,[.106*(1-t)**1.29+.0061 for t in seql(0.,1.,15)],9,'树皮',3)
        for k in range(4,15):
            a=spine[k];rot=(-1)**k*R(.81,1.71)
            b=add(a,mul(g.axis(rot,R(.15,.561)),R(.527,1.136)))
            c=add(b,mul(g.axis(rot+R(-.37,.487),R(-.715,.07)),R(.611,1.261)))
            d=add(c,mul(g.axis(rot+R(-.319,.33),R(-.715,.115)),R(.29,.821)))
            malus.shoot([a,b,c,d],[.033,.021,.0081,.00191],6,'树皮',3)
            for s in range(7):
                p=mixv(b,c,(s+.24)/4.) if s<4 else mixv(c,d,(s-3)/3.)
                az=rot+(-1)**s*R(.632,1.336)
                q=add(p,mul(g.axis(az,R(-.467,.471)),R(.301,.776)))
                tube('树梢',p,q,.0055,.00223,5)
                for n in range(3):
                    theta=az+R(-1.253,1.267)
                    start=mixv(p,q,.273+.357*n)
                    g.tip('槐叶' if s%3 or k%2 else '白槐',start,theta,R(.06,1.051),R(.551,.946),R(.816,.994),R(-1.33,1.33),.11)
                if s in (2,4,6) or (k%3==0 and s==1):
                    drop=add(q,mul(g.axis(az-.134,R(-1.26,-.8)),R(.089,.268)))
                    tube('树梢',q,drop,.00263,.00197,4)
                    anchors.append((drop,az))
    return name,anchors

def build():
    old=hanging.rng.getstate();oldg=g.rng.getstate()
    hanging.rng.seed(11234);g.rng.seed(41314)
    rng=random.Random(56041)
    R=rng.uniform
    keys=[terminal(i) for i in range(4)]
    stems=[stem(i) for i in range(4)]
    trees=[s for s in locations if s[0] in ('刺槐0','刺槐1','刺槐2') and X(622)<s[1]<X(625) and Y(499)<s[2]<Y(651)]
    trees.sort(key=lambda t:t[2])
    for j,tree in enumerate(trees):
        # Alternate the direction and height to make genuine breaks in the shade.
        if j in (3,8,12):continue
        k,x,y,z,a,w,d,h=tree[:8]
        u,v,t=g.forks[k]
        x+=(u*cos(a)-v*sin(a))*w
        y+=(u*sin(a)+v*cos(a))*d
        z+=t*h
        branch,anchors=stems[(j*3+1)%4]
        yaw=(-.283 if j==0 else R(-.504,.596))
        reach=1.037 if j==0 else R(.86,1.046)
        rise=R(.832,1.367)
        place(branch,x,y,z,yaw,(reach,reach,rise),R(.933,1.0))
        with at(x,y,z,yaw):
            for (a,b,c),rot in anchors:
                end=c*rise+z
                if end<2.294 or R(0,1)<.268:continue
                q=R(.84,1.176)
                place(rng.choice(keys),a*reach,b*reach,c*rise,rot+R(-1.426,1.448),(q,q,min(q,(end-1.947)/.388)),R(.882,1.))
    hanging.rng.setstate(old);g.rng.setstate(oldg)
