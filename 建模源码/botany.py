"""Leaf atlases are drawn at build time from compound leaf, bud, vein and petal profiles.
Each textured twig is placed in 3D on a branch. Nothing turns to face the camera.
"""
from finishes import *
from PIL import Image,ImageDraw
from random import Random
r=Random(1104)
f=r.uniform
def color(c,m=1.):
    return (*[max(2,min(255,int(a*m))) for a in c[:3]],255)
def walk(a,b,theta,l):return a+cos(theta)*l,b+sin(theta)*l
def leaf(d,x,y,ang,length,width,c,hue=1,willow=False):
    ex=(cos(ang),sin(ang));ey=(-sin(ang),cos(ang))
    skew=f(-.19,.19)
    def pos(t,s=0):
        o=length*skew*t*(1-t)+width*s
        return (x+length*ex[0]*t+ey[0]*o,y+length*ex[1]*t+ey[1]*o)
    co=color(c,hue);tip=pos(1)
    for side,m in [(1,.91),(-1,1.06)]:
        d.polygon([pos(t,side*w) for t,w in [(0,0),(.12,.56),(.34,.89),(.58,1),(.81,.78),(.943,.41),(1,0)]],
                  fill=color(co,m))
    d.line([pos(0),pos(.5),tip],fill=color(co,1.19),width=1)
    if width>7 and not willow:
        for i in (.36,.54,.67):
            for s in [-1,1]:
                d.line([pos(i),pos(i+.11,.6*s)],fill=color(co,1.08),width=1)
def blossom(d,x,y,R,soft=False,shade=1):
    angle=f(0,tau)
    if soft:cols=r.choice([(255,239,232),(255,248,239),(253,227,219),(251,213,212),(255,218,219)])
    else:cols=r.choice([(251,193,192),(255,229,215),(253,179,188),(252,205,207),(244,157,174),(255,221,211)])
    con=f(.68,1)
    for k in range(5):
        a=k*tau/5+angle
        def point(u,v):
            return (x+R*(cos(a)*u-sin(a)*v),y+R*(sin(a)*u+cos(a)*v)*con)
        m=f(.92,1.075)*shade
        d.polygon([point(u,v) for u,v in [(0,0),(.24,.23),(.58,.43),(.78,.405),(1,.22),(.96,.012),(1.023,-.108),(.89,-.38),(.64,-.47),(.26,-.24)]],fill=color(cols,m))
        d.line([point(.09,.04),point(.51,.153),point(.77,.124)],fill=color((255,205,202),m))
        d.line([point(.044,.052),point(.51,-.091)],fill=color((216,94,139),m))
    R0=R*.16
    d.ellipse([x-R0,y-R0,x+R0,y+R0],fill=color((196,72,78),shade))
    for _ in range(7):
        u,v=walk(x,y,f(0,tau),f(.08,.36)*R)
        d.ellipse([u-.86,v-.86,u+.91,v+.91],fill=(255,212,99,255))
def vine(d,x,y,l):
    def pt(t):
        return x+l*.071*sin(5*t),y+l*t
    d.line([pt(i*.1) for i in range(11)],fill=(118,136,60,255),width=2)
    for j in range(14):
        u,v=pt(j/14);a=(-1)**j;size=(1-j/20)*l/11.
        c=r.choice([(255,251,233),(231,237,205),(253,248,213),(217,227,184),(251,248,233)])
        w=size*f(.64,.93);v+=f(0,5)
        d.line([(u,v),(u+a*w*.946,v+w*.55)],fill=(142,146,79,255),width=2)
        u+=a*w*.88
        d.ellipse((u-w*.71,v-w*.26,u+w*.72,v+w*1.33),fill=color(c,.94))
        d.ellipse((u-w*.48,v+w*.43,u+w*.43,v+w*1.4),fill=color(c,1.02))
        d.ellipse((u-.21*w,v+w*.33,u+.21*w,v+w*.6),fill=color((224,205,147)))
def sprig(name,mode):
    N=768
    im=Image.new("RGBA",(N,N),(93,119,49,0))
    d=ImageDraw.Draw(im)
    angular=mode in ('槐叶','白槐')
    bloom=mode in ('海棠','海棠浅')
    hedge=mode=='黄杨'
    cnt=[0]
    candles=[];flowers=[]
    def twig(x,y,a,L,deep,shade,th):
        ang=a
        dx=f(-.41,.41)
        length=L/5
        points=[(x,y)]
        for j in range(5):
            ang+=f(-.135,.135)+dx*.23
            u,v=walk(x,y,ang,length*f(.88,1.11))
            d.line([(x,y),(u,v)],fill=color((79,68,36) if deep>0 else (99,108,42),shade),width=max(1,round(th*(1-j*.12))))
            points.append((u,v));x,y=u,v
        if deep:
            for j in range(1,6):
                for s in [-1,1]:
                    if j==5 and s<0:continue
                    turn=s*f(.45,1.13) if j<5 else 0
                    ll=f(.38,.62)*L*(1.15-j*.063)
                    twig(*points[j],a+turn,ll,deep-1,shade*f(.87,1.12),th*.43)
        else:
            for j in range(1,6):
                u,v=points[j];size=f(.73,1.13)*(1 if j<5 else .74)
                for side in ([-1,1] if j<5 else [0]):
                    theta=ang+side*(f(.89,1.66) if angular else f(.50,1.35))
                    if angular:
                        c=r.choice([(93,142,50),(99,139,45),(95,145,51),(137,164,60),(110,143,40)])
                        le=f(17,32)*size;w=le*f(.21,.34)
                    elif bloom:
                        if r.random()<.51:continue
                        c=r.choice([(100,136,56),(158,137,67),(117,155,61),(126,142,58),(97,114,35)])
                        le=f(14,31)*size;w=le*f(.16,.33)
                    elif hedge:
                        c=r.choice([(66,103,35),(89,128,32),(117,151,57),(124,156,53),(127,160,52)])
                        le=f(29,58)*size;w=le*f(.25,.40)
                    else:
                        c=r.choice([(88,129,52),(81,110,43),(92,132,57),(136,157,62),(124,151,46)])
                        le=f(23,42)*size;w=le*f(.16,.38)
                    leaf(d,u,v,theta,le,w,c,f(.77,1.19)*shade)
            if mode=='白槐' and r.random()<.18 and points[3][1]<627:
                candles.append((*points[3],f(74,137)))
            if bloom and r.random()<.87:
                for j in [2,4,5]:
                    p=points[j]
                    for t in range(r.randrange(1,5)):
                        u,v=walk(*p,f(0,tau),f(3,27))
                        d.line([p,(u,v)],fill=(136,82,51,255),width=2)
                        if t==0 and r.random()<.76:
                            s=f(4,9)
                            d.ellipse((u-s,v-s*1.22,u+s,v+s),fill=(215,74,114,255))
                            d.ellipse((u-s*.76,v-s*.77,u+s*.13,v+s*.41),fill=(253,154,160,255))
                        else:
                            flowers.append((u,v,f(9.4,19.34),mode=='海棠浅',shade*f(.91,1.14)))
    for i in range(2):
        twig(383+f(-4,4),747,-pi/2+(.12 if i else -.19),f(339,381),2,.841+.118*i,8)
    for p in flowers:blossom(d,*p)
    for p in candles:vine(d,*p)
    im.save(TEX/(name+'.png'),optimize=True)

def strands():
    for k in ['柳梢','草丛','柏']:
        n=512;im=Image.new('RGBA',(n,n),(112,129,47,0));d=ImageDraw.Draw(im)
        if k=='柳梢':
            for j in range(11):
                x=f(165,333);w=f(-223,223);s=f(-54,53);l=f(303,495)
                last=(x,8.)
                for t in range(39):
                    u=t/39
                    p=(x+w*u**.82+sin(u*4)*s,9+l*u)
                    d.line([last,p],fill=(120,118,48,255),width=1 if t>18 else 2)
                    if t>2:leaf(d,*p,pi/2+f(.41,1.1)*(-1)**t,f(14,38),f(1,3),r.choice([(131,155,57),(107,158,47),(158,169,83)]),f(.75,1.14),True)
                    last=p
        if k=='草丛':
            for j in range(233):
                x=f(29,483);dx=f(-111,111);h=f(42,401);w=f(1.4,5.11)
                p=lambda t,s:(x+dx*t*t+s*(1-t*t)*w,512-h*t)
                d.polygon([p(t/8,1) for t in range(9)]+[p(t/8,-1) for t in range(8,-1,-1)],fill=color(r.choice([(98,137,52),(128,149,62),(147,151,76),(83,119,41)]),f(.74,1.16)))
        if k=='柏':
            def shoot(x,y,a,l,depth):
                pts=[walk(x,y,a,l*j/12) for j in range(13)]
                d.line(pts,fill=(67,87,49,255),width=1+depth*2)
                for j in range(1,13):
                    for s in [-1,1]:
                        b=a+s*f(.56,1.11)
                        if depth>0 and j%2==0:shoot(*pts[j],b,l*f(.35,.47)*(1.19-j*.068),depth-1)
                        elif depth==0:
                            leaf(d,*pts[j],b,f(7,19),1.46,(66,107,65),f(.73,1.26))
            shoot(256,507,-pi/2,355,2)
        im.save(TEX/(k+'.png'),optimize=True)
def canopy(k):
    # Secondary crown texture for trees on the far side of the track.
    n=768
    im=Image.new('RGBA',(n,n),(111,144,61,0))
    d=ImageDraw.Draw(im)
    for i in range(84):
        u,v=walk(384,384,f(0,tau),318*sqrt(r.random()))
        tone=f(.58,.98)-.14*(v-440)/361
        for j in range(5):
            a=f(0,tau);l=f(19,97)
            d.line([(u,v),walk(u,v,a,l)],fill=(89,85,42,255),width=2)
            for z in range(6):
                p=walk(u,v,a,l*(1+z)/6)
                if k=='花冠' and r.random()<.52:
                    blossom(d,*p,f(5,14),i%2==0,1.04*tone+.11)
                else:
                    leaf(d,*p,a+(-1)**z*f(.82,2.4),f(11,23),f(4,9),r.choice([(94,139,51),(146,168,65),(112,151,54)]),tone*f(.81,1.24))
    im.save(TEX/(k+'.png'),optimize=True)
def twig_texture(mode):
    # The stem starts at the centre of the image's lower edge. This keeps the visible
    # endpoints attached to their supporting wood even in close-ups.
    size=768
    blossom_mode=mode in ('海棠','海棠浅')
    acacia=mode in ('白槐','槐叶')
    soft=mode=='海棠浅'
    bg=(222,170,171,0) if blossom_mode else (86,122,51,0)
    im=Image.new('RGBA',(size,size),bg)
    d=ImageDraw.Draw(im)
    points=[];drips=[]
    def stick(p,a,l,w,n,M=.05):
        path=[p]
        for i in range(n):
            a+=f(-M,M)
            b=walk(*path[-1],a,l/n)
            d.line((path[-1],b),fill=color((101,74,43) if blossom_mode else (97,88,47),f(.78,1.24)),width=max(1,int(w*(1-.58*i/n))))
            path.append(b)
        return path
    def cluster(p,a,l,col):
        n=r.randrange(3,6)
        for j in range(n):
            q=walk(*p,a+f(-1.4,1.4),f(.56,1.28)*l)
            d.line([p,q],fill=(151,81,64,255),width=2)
            if r.random()<.29:
                u,v=q;rad=f(6,10)
                d.ellipse((u-rad,v-rad*1.39,u+rad,v+rad),fill=color((197,61,96),col))
                d.ellipse((u-.55*rad,v-rad,u+.22*rad,v+.24*rad),fill=color((248,118,154),col))
            else:points.append((*q,f(13,21),soft,col*f(.94,1.10)))
    def frond(p,a,l,shade,flower=False):
        n=r.randint(5,7)
        path=stick(p,a,l,2,n,.181)
        for j,u in enumerate(path[1:]):
            ang=atan2(u[1]-path[j][1],u[0]-path[j][0])
            if blossom_mode and j%3!=1 and r.random()>.29:continue
            for s in ([-1,1] if j<n-1 else [0]):
                if blossom_mode and r.random()<.27:continue
                if acacia:
                    hue=r.choice([(87,133,52),(96,146,50),(111,153,49),(128,159,58),(91,130,47)])
                    le=f(16,34);w=f(.215,.32)*le;turn=s*f(.94,1.48)
                elif blossom_mode:
                    hue=r.choice([(105,129,47),(136,146,52),(99,138,49),(142,112,50),(143,131,56)])
                    le=f(23,43);w=f(.19,.34)*le;turn=s*f(.55,1.38)
                else:
                    hue=r.choice([(73,111,51),(118,144,51),(100,140,51),(86,124,46)])
                    le=f(23,48);w=f(.232,.39)*le;turn=s*f(.57,1.39)
                leaf(d,*u,ang+turn,le,w,hue,shade*f(.78,1.23))
        if flower:
            if blossom_mode:cluster(path[-1],a,l*.33,shade)
            if mode=='白槐' and p[1]<540:drips.append((*p,f(103,165)))
    main=stick((384,770),f(-1.61,-1.53),f(474,536),9,12,.039)
    for i in range(1,12):
        side=(-1)**i
        origin=main[i]
        a=-pi/2+side*f(.51,1.26)
        L=f(162,234)*(1.10-i*.042)
        path=stick(origin,a,L,4,6,.174)
        ton=f(.75,1.03)
        if blossom_mode:
            for j in [2,4,6]:
                frond(path[j],a+f(-1.6,1.6),f(37,79),ton,False)
                if r.random()<.83:cluster(path[j],a,f(19,38),ton)
            if i%3==0:cluster(origin,a,f(14,31),ton)
        else:
            for j in range(1,7):
                turn=0 if j==6 else (-1)**j*f(.6,1.56)
                frond(path[j],a+turn,f(51,108),ton,mode=='白槐' and r.random()<.231)
    for a in [-2.5,-2.15,-1.54,-.82,-.57]:
        frond(main[-1],a,f(74,112),1.,True)
    for point in points:blossom(d,*point)
    for drip in drips:vine(d,*drip)
    im.save(TEX/(mode+'.png'),optimize=True)
def botany():
    for k in ['槐叶','白槐','海棠','海棠浅','乔木']:twig_texture(k)
    sprig('黄杨','黄杨')
    strands()
    for k in ['疏林','花冠']:canopy(k)
if __name__=='__main__':botany()
