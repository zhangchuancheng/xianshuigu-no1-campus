"""刺槐的复叶和下垂花序，用于球场边近景。单位为米。"""
from mesh import *
from finishes import TREE
from malus import shoot
rng=random.Random(47219)
r=rng.uniform
def direction(a,p=0):
    return (cos(p)*cos(a),cos(p)*sin(a),sin(p))

def pinnate(p,a,up,length,scale):
    n=rng.choice([5,6,7])
    dt=direction(a,up)
    last=p
    for i in range(n):
        f=(i+1)/n
        base=add(add(p,mul(dt,length*f)),(0,0,length*(.24*f-.39*f*f)))
        tube('嫩萼',last,base,.0015*scale,.00074*scale,3)
        last=base
        for s in ([-1,1] if i<n-1 else [0]):
            ray=a+s*r(1.04,1.72);incline=up*.56+r(-.43,.36)
            d=direction(ray,incline)
            width=direction(ray+pi/2,r(-.4,.4))
            l=r(.038,.067)*scale*(.87+.13*sin(f*pi))
            ll=l*r(.23,.335)
            mid=add(add(base,mul(d,l*.54)),(0,0,.003))
            end=add(base,mul(d,l))
            tint=r(.73,1.)
            k=rng.choice(['嫩叶','老叶','嫩叶','叶背'])
            for side in [-1,1]:
                a1=add(add(base,mul(d,l*.352)),mul(width,side*ll*.84))
                a2=add(add(base,mul(d,l*.743)),mul(width,side*ll))
                a3=add(add(base,mul(d,l*.937)),mul(width,side*ll*.62))
                u=.5+.49*side
                uv=[(.5,.014),(u,.344),(u,.743),(.5,.527)]
                a4=add(add(base,mul(d,l*.211)),mul(width,side*ll*.654))
                face(k,[base,a4,mid],[(.5,.014),(u,.211),(.5,.527)],cols=[.58*tint,.803*tint,tint])
                face(k,[a4,a1,a2,mid],[(u,.211),*uv[1:]],cols=[.803*tint,.84*tint,.948*tint,tint])
                face(k,[mid,a2,a3,end],[(.5,.527),(u,.743),(u,.932),(.5,.998)],cols=[tint,tint,.98*tint,.79*tint])
            if i%3==1 and s>0:tube('嫩萼',base,mid,.00058,.00032,3)
def blossom(p,a,length,open_factor):
    # A greenish calyx, round folded banner and two pale wings. Half-open
    # flowers gradually give way to pointed buds at the bottom of a raceme.
    d=direction(a,-.78+.32*open_factor)
    u=direction(a+pi/2)
    v=cross(d,u)
    def point(x,y,z):
        return add(p,mul(add(mul(d,x),add(mul(u,y),mul(v,z))),length))
    t=r(.916,1.)
    b=point(.265,0,0)
    tube('嫩萼',p,b,length*.061,length*.17,4)
    w=.173+.087*open_factor
    a0=point(.62,0,-.04);a1=point(1.06,0,-.12)
    mid=point(.821,0,-.077)
    tube('白蕊',b,a0,length*.161,length*w,7,t)
    tube('槐瓣',a0,mid,length*w,length*w*.841,7,t)
    tube('槐瓣',mid,a1,length*w*.841,length*.036,7,t,caps=True)
    if open_factor<.25:return
    inner=point(.684,0,.276)
    for side in [-1,1]:
        a0=point(.408,side*.252,.174)
        a1=point(.686,side*w*1.46,.272)
        a2=point(.954,side*w,.36+.163*open_factor)
        wing=point(.521,side*.329,.276)
        cap=point(.901,side*w*1.381,.365+.065*open_factor)
        face('白蕊',[b,a0,wing,inner],t=t)
        face('槐瓣',[inner,wing,a1,cap],t=t)
        face('槐瓣',[inner,cap,a2,point(.931,0,.461)],t=t)
        face('白蕊',[b,point(.59,side*.323,-.068),point(.82,side*.276,-.126),point(.95,0,-.083)],t=t)
        face('槐瓣',[point(.82,side*.276,-.126),point(.957,side*.176,-.177),point(1.026,0,-.096),point(.95,0,-.083)],t=t)
    tube('花心',inner,point(.822,0,.33),length*.107,length*.051,4)
def cascade(p,length,az):
    n=rng.randint(13,19)
    last=p
    kink=r(-.16,.17)
    for i in range(n+1):
        t=.11+.87*i/n
        a=az+2.40142*i+r(-.16,.16)
        root=add(p,mul((kink*t+.042*sin(t*6.+az),.067*t*sin(t*5+az),-t),length))
        tube('嫩萼',last,root,.0026-t*.0018,.00234-t*.0017,4)
        last=root
        stem=add(root,mul(direction(a,-.23-.45*t),length*(.059-.021*t)))
        tube('嫩萼',root,stem,.00168,.00132,3)
        blossom(stem,a,r(.026,.035)*(1.16-.52*t),max(0.,1.18-1.27*t))
def bough(key):
    with group(key,TREE,asset=True,detail='flowering'):
        p=(0.,0.,0.)
        length=r(3.24,4.31);diagonal=r(-.49,.49)
        frame=[p];widths=[.063]
        for j in range(1,8):
            t=j/7
            q=(length*t,diagonal*t+sin(t*5)*.087,r(-.089,.099)+1.971*t-2.277*t*t)
            frame.append(q)
            widths.append(.058*(1.-t)**1.19+.0039)
            p=q
        shoot(frame,widths,9,'树皮')
        # Break the silhouette of the terminal branch with a few new shoots.
        # Its position is independent of the sprays lower down the stem.
        saved=rng.getstate()
        end=frame[-1]
        for angle in (-.53,.12,.76):
            v=add(end,mul(direction(angle,r(.139,.715)),r(.17,.31)))
            q=add(v,mul(direction(angle+.25,r(-.261,.94)),r(.09,.22)))
            shoot([end,v,q],[.00379,.00261,.00103],5,'细枝')
            for k in range(4):
                a=angle+(-1)**k*r(.35,1.63)
                p1=mixv(v,q,k/3.)
                pinnate(p1,a,r(-.501,.633),r(.164,.288),r(.792,1.184))
            cascade(q,r(.192,.301),angle)
        rng.setstate(saved)
        for j in range(2,8):
            p=frame[j]
            k=(-1)**j
            a=k*r(.35,1.68);l=r(.49,1.109)
            m=add(p,mul(direction(a,r(.046,.57)),l*.58))
            q=add(m,mul(direction(a+r(-.49,.49),r(-.84,.155)),l*.57))
            shoot([p,m,q],[.017,.00944,.00411],7,'树梢')
            for j1 in range(4):
                t0=(j1+1)/4
                t0s=.5*(1.-t0)**2*t0*dist(m,q)
                v=add(mixv(m,q,t0),mul(sub(unit(sub(m,p)),unit(sub(q,m))),t0s))
                t=a+(-1)**j1*r(.65,1.62)
                u=add(v,mul(direction(t,r(-.21,.74)),r(.186,.429)))
                shoot([v,add(mixv(v,u,.519),(.009,.006,.019)),u],[.005,.0031,.00196],5,'细枝',2)
                for it in range(4):
                    pp=mixv(v,u,(it+.96)/4)
                    pinnate(pp,t+(-1)**it*r(.42,1.29),r(-.633,.71),r(.165,.233),r(.85,1.254))
                if j1!=2:
                    cascade(mixv(v,u,.69),r(.126,.246),r(0,tau))
                    if j1==1:cascade(u,r(.119,.236),r(0,tau))
            for it in range(4):
                q0=mixv(p,m,r(.286,1.))
                az=a+r(-1.56,1.56);l0=r(.66,1.046)
                axis=direction(az,r(.261,1.58))
                x1=mul(direction(az+pi*.5),.403*l0)
                end=add(q0,mul(axis,l0))
                face('槐叶',[sub(q0,x1),add(q0,x1),add(end,x1),sub(end,x1)],uvrect(),r(.83,1.))
def build():
    for j in range(3):bough('槐花串 · '+str(j+1))
def arrange(u,v,origin,rot,scale,sz):
    x,y,z=origin
    p=add(P(u,v,.019),((x*cos(rot)-y*sin(rot))*scale,(x*sin(rot)+y*cos(rot))*scale,sz*z))
    a=0 if u<640. else pi
    for s in [-1,1]:
        if s<0 and rng.random()<.44:continue
        dim=r(.862,1.159)
        key='槐花串 · '+str(rng.randrange(3)+1)
        place(key,*p,a+s*r(.19,.851),(dim,dim,min(1.,max(.42,p[2]-.93))),r(.941,1.))
