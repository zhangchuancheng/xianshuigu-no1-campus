"""北拱门内的高树与树池。按冬季视频留下透景的分叉，树种、树距均待现场复核。"""
from finishes import *
import malus
import groves as g

mat('斑驳浅皮','ffffff','pale_bark.jpg',1.72,.94,norm=.43)
mat('高枝褐皮','c3bba9','pale_bark.jpg',1.1,.96)
def texture():
    import numpy as np
    import surfaces as sf
    st=sf.noise
    try:
        sf.noise=np.random.default_rng(201311)
        n=768
        f=lambda a,b=None:sf.tile_noise(n,a,b)
        grit=f(n)
        fibres=f(216,28)+.52*f(483,69)
        # Broken plates in three colours. All component noise is periodic.
        body=f(13,9)+.45*f(28,24)+.26*f(63,49)+.109*f(126,104)+.063*f(293,272)
        body+=.073*fibres+.031*grit
        light=np.clip((body-.071)*27,0,1)
        dark=np.clip((-body-.83)*24,0,1)
        thickness=(1.-light)*.83+dark
        edges=(np.exp(-abs(body-.087)*24)+np.exp(-abs(body+.843)*23))*.756
        rgb=np.asarray([172.,163.,137.])+np.asarray([49.,49.,51.])*light[:,:,None]
        rgb-=np.asarray([47.,43.,39.])*dark[:,:,None]
        tint=f(6,4)*8.4+f(93,88)*3.34+7.8*grit+fibres*3.2-edges*31.
        sf.store('pale_bark.jpg',rgb+tint[:,:,None],92)
        sf.normal('pale_bark',thickness*.75+fibres*.16+grit*.16-edges*.55,.96)
    finally:sf.noise=st

def specimen(i):
    rand=random.Random(98413+278*i)
    R=rand.uniform
    name='北院 · 浅皮行道树'+str(i+1)
    thickness=(.214,.242,.199,.225)[i]
    with group(name,TREE,asset=True,detail='hero'):
        h=(2.59,2.976,3.29,2.684)[i]
        phase=R(0,tau)
        bend=g.axis(phase,R(-.022,.027))
        knots=[]
        for t in [-.021,.081,.222,.441,.679,.846,.93,1.,1.064]:
            knots.append(add((R(-.016,.016),R(-.021,.021),t*h),mul(bend,t*.222)))
        rads=[thickness*f for f in (1.376,1.121,1.031,.978,.912,.89,.948,1.046,.742)]
        malus.shoot(knots,rads,16,'斑驳浅皮',3)
        for j in range(7):
            a=j*tau/7+R(-.12,.12)
            axis=g.axis(a,0.)
            L=R(.467,.72)
            malus.shoot([add(knots[2],mul(axis,.093)),add(knots[1],mul(axis,.204)),add((0,0,.066),mul(axis,.536*L)),mul(axis,L)],
                        [.071,.074,.061,.008],6,'高枝褐皮',2)
        # Scars of the limbs pollarded in earlier years.
        for j in range(3):
            a=phase+2.4*j+R(-.369,.369)
            d=g.axis(a,R(.229,.386))
            p=knots[6+j%2]
            q=add(p,mul(d,thickness*R(1.12,1.45)))
            tube('斑驳浅皮',p,q,.096,.071,10)
            tube('高枝褐皮',q,add(q,mul(d,.022)),.071,.049,10,.91,True)
        # The main forks angle out across the road before turning upwards.
        limbs=5 if i in (1,3) else 4
        for j in range(limbs):
            a=tau*j/limbs+R(-.302,.299)
            lift=R(4.54,6.98) if j<4 else R(5.77,7.33)
            spread=R(2.12,3.64) if j<4 else R(.59,1.31)
            if j==0:spread=R(3.07,4.02)
            p=knots[6+(j%3)]
            arm=[p]
            for t in (.085,.232,.429,.612,.833,1.0):
                length=spread*(1-(1-t)**1.67)
                az=a+R(-.087,.092)
                arm.append(add(add(p,mul(g.axis(az,0),length)),(0,0,lift*(t**1.324+.028*sin(5.*t)))))
            r=R(.104,.139)
            malus.shoot(arm,[r*f for f in (1.11,1.,.789,.651,.426,.239,.086)],9,'斑驳浅皮',3)
            for k in range(1,9):
                b=a+(-1)**k*R(.512,1.816)
                seg=1+k//2
                start=arm[seg] if k%2 else mixv(arm[seg],arm[seg+1],.331)
                wing=[start]
                alt=R(.422,1.15)
                length=R(1.91,3.124) if k<6 else R(1.45,2.08)
                for t in (.31,.67,1.):
                    m=b+R(-.18,.18)
                    wing.append(add(start,mul(g.axis(m,min(1.478,alt+.597*t-.33)),length*t)))
                r=R(.036,.066)*(1-k/17)
                malus.shoot(wing,[r,r*.791,r*.402,.0031],6,'高枝褐皮',2)
                for s in range(4):
                    a2=b+(-1)**s*R(.482,1.373)
                    base=mixv(wing[1],wing[2],R(.022,.936)) if s<2 else wing[s-1]
                    finish=add(base,mul(g.axis(a2,R(.141,1.31)),R(.715,1.518)))
                    v=add(mixv(base,finish,.471),mul(g.axis(a2+.442,-.59),R(.086,.214)))
                    tube('树梢',base,v,.0156,.0088,5)
                    tube('树梢',v,finish,.0096,.0032,4)
                    for t in range(3):
                        origin=mixv(v,finish,R(.186,.903))
                        orient=a2+R(-1.973,1.973)
                        end=add(origin,mul(g.axis(orient,R(-.17,1.2)),R(.18,.477)))
                        tube('树梢',origin,end,.0044,.0017,3)
                        # A light canopy at first leaf. Avoid an opaque tunnel.
                        power=min(1.,.646+.026*end[2]+R(-.067,.086))
                        g.tip('乔木',origin,orient,R(-.49,1.328),R(.769,1.207),power,R(-1.25,1.23),R(-.148,-.068))
                        if t==0:
                            g.tip('乔木',finish,orient+2.2,R(.26,1.237),R(.905,1.29),power,R(-.86,.86))
    return name,thickness

def curb(lo,hi,v,s):
    # s points from the roadway into the planting bed.
    x,y=X((lo+hi)*.5),Y(v)
    length=(hi-lo)*S
    r=.124
    rect('土',x,y+s*.119,length,1.427,.141,.863)
    for b in (-1,1):
        box('路边',x+b*(length/2-.071),y+s*.095,.016,.142,1.584,.143,.924)
    n=round(length/1.082)
    for k in range(n):
        xp=x+length*((k+.5)/n-.5)
        box('路边',xp,y-s*.638,.013,length/n-.008,r,.153,.882+.056*sin(k*3.7))
        box('路边',xp,y-s*.636,.165,length/n-.008,r-.018,.008,.969)
        if k%3==1:box('阴缝',xp,y-s*.701,.054,.082,.008,.037,.751)
    for edge in (lo,hi):
        if (edge,v) not in ((749.7,479.93),(742.8,499.29),(770.1,475.39)):continue
        # Small kerb end posts visible at the junctions.
        x=X(edge)
        col('基石',x,y-s*.608,.016,.114,.343,12,.883,r2=.093)
        col('檐口',x,y-s*.608,.356,.096,.022,12,.919)
        solid(x,y-s*.608,.217,.224,'post')

def build():
    old=g.rng.getstate()
    g.rng.seed(200422)
    var=[specimen(j) for j in range(4)]
    R=g.R
    for code,s,v,runs,poses in [
      ('N11',-1,475.39,[(662.3,698.69),(706.6,749.7),(770.1,776.22),(781.62,803.29),(817.74,874.)],
            [665.8,679.71,693.63,709.31,723.35,737.86,748.46,772.52,786.74,801.01,821.37,834.42,848.88,863.33,873.17]),
      ('N12',1,494.75,[(657.9,694.),(697.,717.47),(724.7,742.8),(745.15,753.),(764.51,806.12),(826.72,871.3)],
            [662.48,676.86,691.27,705.13,716.4,730.12,746.24,765.6,779.42,795.8,828.41,837.51,851.6,865.64])]:
        with assembly(code),group('北院东西主路 · '+('北列树池' if s<0 else '南列树池'),PATH):
            for lo,hi in runs:
                curb(lo,hi,v,s)
                g.hedge(lo+.16,v-s*.248,hi-.16,v-s*.248,.831 if s<0 else .861,1.156)
            for i,u in enumerate(poses):
                idx=(2*i+i//2+(s+1)//2)%4
                name,r=var[idx]
                y=v+s*R(.16,.496)
                az=-s*pi/2+R(-.483,.51)
                k=R(.846,1.06)
                h=R(.922,1.137)
                # The gap in the trees beside the library is visible from
                # the basketball court. The south row does not form a wall.
                if s<0 and 705<u<780:
                    k*=.776;h*=.774
                elif s>0 and u<788:
                    k*=.711;h*=.748
                elif u<705:
                    k*=.87;h*=.842
                place(name,*P(u,y,.087),az,(k,k,h),(R(.901,1.),R(.912,1.),R(.774,.956)))
                g.planted.append((u,y,'浅皮行道树'))
                solid(X(u),Y(y),2.09*r*k,2.09*r*k,'trunk')
            for lo,hi in runs:
                for u in seql(lo+.5,hi-.5,round((hi-lo)*.63)):
                    x=u+R(-.266,.263)
                    place('草坪簇'+str(g.rng.randrange(3)),*P(x,v+s*R(.917,1.466),.139),R(-pi,pi),R(.299,.768))
    g.rng.setstate(old)
