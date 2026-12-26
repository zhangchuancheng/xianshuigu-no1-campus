"""枝条骨架、花序、植物实例和林下地被。主校道以槐花记忆为参考，位置为估计。"""
from finishes import *
import mesh as geom
import hanging,malus,banks
from grounds import paths, beside, gardens
rng=random.Random(1956)
R=rng.uniform
choose=rng.choice
forks={}
mat('嫩叶','7b9e38','veins.jpg',rough=.84,kind='bloom')
mat('叶背','afbf5b','veins.jpg',rough=.83,kind='bloom')
mat('老叶','537832','veins.jpg',rough=.86,kind='bloom')
mat('细枝','6d5a3b',rough=.87)
mat('槐瓣','fffff3',rough=.72,kind='bloom')
mat('花心','f6edaa',rough=.76,kind='bloom')
mat('嫩萼','bdd075',rough=.8)
mat('杨树皮','e3e2d3','bark_brown_01.jpg',1.83,.98,norm=.45)
def axis(a,up):
    return (cos(a)*cos(up),sin(a)*cos(up),sin(up))
def branch(p,q,r0,r1,n=6,split=2,t=1):
    ps=[p]
    l=dist(p,q)
    for j in range(1,split):
        ps.append(add(mixv(p,q,j/split),mul(axis(R(0,tau),R(-1.2,1.2)),R(.022,.088)*l)))
    ps.append(q)
    if r0>.019 and split>=2:
        support=ps.copy()
        support[0]=add(p,mul(unit(sub(ps[1],p)),-.238*r0))
        support[-1]=add(q,mul(unit(sub(q,ps[-2])),.348*r1))
        malus.shoot(support,seql(r0,r1,len(ps)),n,'树皮',2)
        return ps
    for j,(s,e) in enumerate(zip(ps,ps[1:])):
        t0=j/split;t1=(j+1)/split
        d=unit(sub(e,s))
        tube('树皮' if r0>.019 else '树梢',add(s,mul(d,-.23*mix(r0,r1,t0))),
            add(e,mul(d,.21*mix(r0,r1,t1))),mix(r0,r1,t0),mix(r0,r1,t1),n,t=t)
    return ps
def card(k,p,q,side,w,t=1,flip=False,curl=0):
    d=mul(unit(side),w*.5)
    a=add(p,mul(d,-1));b=add(p,d);c=add(q,d);e=add(q,mul(d,-1))
    if k in ('乔木','白槐','槐叶','疏林','海棠','海棠浅') and w>.65:
        # Slightly arch each spray around its midrib. Every half twists in depth
        # in its own plane, so a glancing view still gives a broken silhouette.
        guide=unit(cross(sub(q,p),d))
        bow=mul(guide,(curl if curl else .084)*w)
        rib=[p,add(mixv(p,q,.48),bow),q]
        for s in [-1,1]:
            flank=[]
            for j,v in enumerate(rib):
                u=mul(d,s*(.92 if j!=1 else 1))
                flank.append(add(add(v,u),mul(guide,w*(-.16+.077*s*(j-1)))))
            for i,h0,h1 in [(0,0.,.48),(1,.48,1.)]:
                end=.5+.5*s*(-1 if flip else 1)
                pts=[rib[i],flank[i],flank[i+1],rib[i+1]]
                uv=[(.5,h0),(end,h0),(end,h1),(.5,h1)]
                cols=[t*(.814+.104*i),t*(.891+.085*i),t,t*(.93+.06*i)]
                if s<0:pts.reverse();uv.reverse();cols.reverse()
                face(k,pts,uv,cols=cols)
    elif curl:
        twist=mul(unit(cross(sub(q,p),d)),curl*w)
        u=add(mixv(a,e,.51),twist);v=add(mixv(b,c,.51),twist)
        face(k,[a,b,v,u],uvrect(-1 if flip else 1,.51,int(flip),0),t)
        face(k,[u,v,c,e],uvrect(-1 if flip else 1,.49,int(flip),.51),t)
    else:face(k,[a,b,c,e],uvrect(-1 if flip else 1,1,int(flip),0),t)
def tip(k,p,a,elev,l,t=1,tilt=0,curl=0):
    # The pale sprays in the atlas hang down the leaf axis. A horizontal
    # twig uses plain compound leaves and the separate vertical mesh flowers.
    if k=='白槐' and (elev<.658 or abs(tilt)>.881):k='槐叶'
    d=axis(a,elev)
    u=axis(a+pi*.5,0)
    v=cross(d,u)
    side=add(mul(u,cos(tilt)),mul(v,sin(tilt)))
    q=add(p,mul(d,l))
    card(k,p,q,side,l*R(.83,1.13),t,R(0,1)<.49,curl)

def trunk(h,girth,root=0,bend=.06,hero=False,wash=False):
    p=(0,0,-.066);ps=[p];a=R(0,tau)
    n=13 if hero else 8
    r=R(.95,1.08)*girth
    previous=None
    top=0.
    m=13 if hero else 9
    material='杨树皮' if '毛白杨' in (geom.cur_id or '') else '树皮'
    def section(pos,r,alpha):
        return [add(pos,((r+.032*r*sin(5*b+alpha))*cos(b),(r+.061*r*cos(4*b-alpha))*sin(b),0)) for b in seql(0,tau,m+1)]
    for j in range(n):
        t=(j+1)/n
        b=a+R(-1.24,1.24)
        p=add(p,(h*bend/n*cos(b)+h*.013*R(-.8,.8),h*bend/n*sin(b)+h*.013*R(-.8,.8),h/n))
        amount=(1-t**1.48)*r*.92+r*.08
        tint=R(.84,1)
        if previous is None:previous=section(ps[0],girth*1.48,0.)
        nxt=section(p,amount,.69*t)
        v1=top+dist(p,ps[-1])/1.93
        for i in range(m):
            face('树干 · 石灰水' if wash and not j else material,[previous[i+1],previous[i],nxt[i],nxt[i+1]],uvrect(.813/m,v1-top,.813*(m-i-1)/m,top),
                 cols=[.56 if j==0 else before,.56 if j==0 else before,tint,tint])
        before=tint;previous=nxt;top=v1
        ps.append(p)
    for j in range(8 if hero else 5):
        a=tau*j/(8 if hero else 5)+R(-.17,.17)
        h0=girth*R(1.22,2.38)
        ex=girth*R(1.74,3.85)*cos(a);ey=girth*R(1.7,3.35)*sin(a)
        rad=min(hypot(ex,ey)*1.098,.724)
        # Rounded flares follow the foot of the stem into the soil. Tangled
        # roots disappear just below grade instead of ending on the paving.
        loc=min(.726,1.04*girth/ps[1][2])
        x0,y0,_=mixv(ps[0],ps[1],loc)
        def foot(u,h,b=0):return (x0+u*cos(a+b),y0+u*sin(a+b),h)
        wet='树干 · 石灰水' if wash else material
        malus.shoot([foot(.57*girth,h0*.779),foot(girth*1.117,girth*.705),
                     foot(rad*.756,.012,.088*sin(a*5.81)),foot(rad,-.086,.135*cos(a*3.16))],
                    [girth*.487,girth*.427,girth*.197,.013],6,wet,2 if hero else 1)
    return ps

mat('花瓣外','ffe6df',rough=.71,kind='bloom')
mat('花瓣内','f5abb5',rough=.82,kind='bloom')
mat('蓓蕾','d96885',rough=.72)
mat('花蕊','e8b34b',rough=.75)
mat('白蕊','fff9eb',rough=.71,kind='bloom')
mat('槐蕊','eef1c7',rough=.75,kind='bloom')
mat('苞萼','8f9e40',rough=.8)
def raceme(p,size):
    points=[p]
    for i in range(7):points.append(add(points[-1],(size*.029*cos(i*.65),size*.017*sin(i*.5),-size*.141)))
    chain('苞萼',points,.0031,4)
    for m in range(13):
        q=points[1+m//2]
        u=m*2.4;r=size*(.044-.0022*m)
        v=add(q,(r*1.06*cos(u),r*1.06*sin(u),-r*.65))
        tube('苞萼',q,v,r*.44,r*.71,4)
        w=add(v,(r*.67*cos(u),r*.67*sin(u),-r*1.09))
        tube('白蕊',v,w,r*.64,r,5)
        tube('槐蕊',w,add(w,(0,0,-r*.66)),r,r*.14,5)
def flower(p,r=1):
    # Individual five-petal blossoms at the lowest branch tips
    d=axis(R(0,tau),R(-.87,1.07));u=unit(cross(d,(0,0,1)));v=cross(d,u)
    for j in range(5):
        a=(j+.21)*tau/5
        def q(m,n,k):
            return add(p,mul(add(add(mul(u,m*cos(a)-n*sin(a)),mul(v,m*sin(a)+n*cos(a))),mul(d,k)),r))
        face('花瓣内',[p,q(.41,-.21,.08),q(.56,0,.13),q(.41,.21,.08)],uvrect())
        face('花瓣外',[q(.41,-.21,.08),q(.86,-.39,.32),q(1,-.02,.49),q(.55,.01,.13)],uvrect())
        face('花瓣外',[q(.55,-.01,.13),q(1,.02,.49),q(.86,.39,.32),q(.41,.21,.08)],uvrect())
        tube('花蕊',p,q(.23,0,.34),.001,.0017,3)
def crabapple(name,key,h,width,girth):
    # Open bowl shape: a short trunk and curved scaffold limbs. Low flowers
    # are real coloured petals and buds, interleaved with fine sprigs in the canopy.
    with group(name,TREE,asset=True,detail='hero'):
        scaffolds=[]
        h0=R(1.28,1.87)
        stem=trunk(h0,girth,bend=.089,hero=True)
        forks[name]=stem[-1]
        n=10
        for j in range(n):
            a=j*2.4+R(-.52,.52)
            spread=R(.75,1.17) if j<7 else R(.15,.52)
            r=width*spread
            peak=h*R(.84,1.02) if j>=7 else h*R(.53,.84)
            base=stem[-1-(j%4)]
            pts=[base]
            for i in range(1,6):
                f=i/5
                theta=a+R(-.061,.061)+.084*sin(3.87*f+j)
                pts.append((base[0]+r*(f**1.09)*cos(theta),base[1]+r*(f**1.05)*sin(theta),
                            mix(base[2],peak,f**.73)+R(-.079,.077)))
            start=girth*R(.353,.517)
            twig=[pts[0]]
            for i,(p,q) in enumerate(zip(pts,pts[1:])):
                wiggle=mul(axis(R(0,tau),R(-1.2,1.2)),R(.013,.047)*dist(p,q))
                twig.extend([add(mixv(p,q,.5),wiggle),q])
            malus.shoot(twig,[mix(start,.0067,(j/10)**.917) for j in range(11)],8,'树皮',3)
            for k in range(1,6):
                p=pts[k]
                a1=a+(-1)**k*R(.58,1.54)
                elevation=R(-.21,1.06) if k>2 else R(.39,1.33)
                size=R(.50,.97)
                B=branch(p,add(p,mul(axis(a1,elevation),size)),.018 if k<4 else .011,.005,5,3)
                for m in range(1,4):
                    q=B[m]
                    az=a1+(-1)**m*R(.35,1.49)
                    elev=R(-.44,1.13) if q[2]>2.53 else R(.23,1.28)
                    L=R(.23,.59)
                    q1=add(q,mul(axis(az,elev),L))
                    tube('树梢',q,q1,.006,.0026,4)
                    for it in range(4):
                        phi=az+R(-1.93,1.91)
                        inc=R(-.71,1.37) if q1[2]>2.4 else R(.24,1.42)
                        u=mixv(q,q1,R(.17,1))
                        spr=key if R(0,1)<.92 else ('海棠' if key=='海棠浅' else '海棠浅')
                        tip(spr,u,phi,inc,R(.64,.99),R(.89,1),R(-1.63,1.63),R(.038,.146))
                    if q1[2]<3.25 and k>1:scaffolds.append((q,q1))
        rng.shuffle(scaffolds)
        for p,q in scaffolds[:45]:
            for j in range(4):
                a=R(0,tau)
                x=mixv(p,q,R(.2,.98));y=add(x,mul(axis(a,R(-.55,1.19)),R(.045,.114)))
                tube('树梢',x,y,.0026,.0016,3)
                if j==1:oval('蓓蕾',*y,.012,.012,.017,1,5,3)
                else:flower(y,R(.023,.035))
def leafy_tree(name,key,h,width,girth,hero=False):
    bloom=key in ['海棠','海棠浅'];loc=key=='槐叶';willow=key=='柳梢';slender=key=='杨'
    with group(name,TREE,asset=True,detail='hero' if hero else 'tree'):
        ps=trunk(h*(.72 if bloom else .78 if willow else .91),girth,hero=hero,bend=R(.014,.068))
        if willow:forks[name]=ps[3]
        if loc:forks[name]=min(ps,key=lambda p:abs(p[2]-2.55))
        limb_count=14 if hero else (14 if slender else 11)
        rotation=R(0,tau);extra=[]
        for i in range(limb_count):
            f=(.337 if not slender else .291)+.61*(i+R(-.16,.19))/limb_count
            if bloom:f-=.063
            a=i*2.39996+rotation+R(-.36,.36)
            branch_i=max(2 if slender or willow else 3,min(len(ps)-2,int(f*(len(ps)-1))))
            p=ps[branch_i]
            total_r=width*(1.08-.55*f)*R(.71,1.24)
            length=h*min(.98-f,R(.143,.371))
            if slender:
                length*=1.56;total_r*=.81
            if bloom:length*=.77
            if willow:length*=.89
            if i==limb_count-1:total_r*=.42
            direction=axis(a,0)
            q=add(add(p,mul(direction,total_r)),(0,0,length))
            r0=girth*(1-f)**.61*R(.48,.72)
            A=branch(p,q,r0,.014 if hero else .008,7 if hero else 6,4 if hero else 3)
            for j in range(5 if hero else 4):
                u0=R(.1,.32)+j*(.155 if hero else .213)
                start=mixv(A[-2],q,(u0-.75)*3.5) if u0>.75 else A[min(int(1+j*.68),len(A)-1)]
                sec_a=a+(-1)**j*R(.23,1.57)
                le=width*R(.274,.621)
                if slender:le=R(.34,.74)
                ang=R(.15,.92) if not slender else R(.81,1.48)
                if willow:ang-=.19
                if j==0 and not slender:ang-=.39
                end=add(start,mul(axis(sec_a,ang),le))
                B=branch(start,end,max(.012,r0*.37),.005,5 if hero else 4,2 if hero else 1)
                if willow:
                    for k in range(6):
                        v=mul(axis(sec_a+R(-1.7,1.7),R(-.33,.38)),R(.44,1.2))
                        a0=B[rng.randint(1,len(B)-1)]
                        a1=add(a0,v);lz=min(a1[2]-R(.07,1.4),R(1.22,5.43))
                        tube('树梢',a0,a1,.009,.0025,4)
                        banks.willow_spray(a0,a1,k,sec_a,name.startswith('疏柳'))
                        if name.startswith(('岸柳','疏柳')):
                            # Low branches lean over the water. Keep a passage
                            # under branches on the inland side of the trunk.
                            water=max(0.,min(1.,(a1[1]-.65)*.77))
                            if name.startswith('疏柳'):
                                zmin=mix(R(2.861,4.173),R(.86,2.12),water)
                                lz*=R(.63,.958)
                            else:zmin=mix(R(2.38,3.72),R(.21,1.19),water)
                            lz=min(lz,a1[2]-zmin)
                        if a1[2]>2.38 and k%2==0:
                            tw=mul(v,.408)
                            card('柳梢',add(add(a1,tw),(0,0,-.618)),add(mixv(a0,a1,.637),(0,0,.29)),axis(sec_a-.683,0),.739,.899,k==4,.067)
                        if lz<.4:continue
                        for s in [0.,1.25]:
                            w=R(1.07,1.67)*(.627 if name.startswith('疏柳') else 1.)
                            card('柳梢',add(a1,(v[0]*.59,v[1]*.56,-lz)),a1,axis(sec_a+s,0),w,R(.81,1),False,.075)
                        if k==0 or (k==3 and i>5):
                            top=add(a1,(v[0]*.425,v[1]*.507,-min(lz,.52)))
                            card('柳梢',top,add(a0,(0,0,.251)),axis(sec_a+.361,0),.61,.886,False,.041)
                    continue
                for k in range(3 if hero else 2):
                    angle=sec_a+(k-1)*1.13+R(-.95,.95)
                    elev=R(-.33,1.27) if B[-1][2]>3.5 else R(.07,1.27)
                    if slender:elev=R(.47,1.54)
                    if bloom:elev-=.17
                    loc_length=R(.31,.83)*(.69 if bloom else 1)
                    q0=B[1 if k==0 else -1]
                    q1=add(q0,mul(axis(angle,elev),loc_length))
                    if hero:tube('树梢',q0,q1,.009,.003,4)
                    else:
                        q1=mixv(q0,q1,.649)
                        tube('树梢',q0,q1,.0064,.0029,4)
                    # Foliage is denser near the crown but admits patches of sky.
                    tip_size=R(.986,1.477) if hero else R(1.11,1.657)
                    if bloom:tip_size*=.66
                    if slender:tip_size*=.757
                    energetic=.765+.16*min(1,q1[2]/h)+R(-.071,.126)
                    for m in range(4 if hero else 5):
                        az=angle+R(-1.7,1.7)
                        up=R(-.6,1.15) if q1[2]>3.61 else R(-.07,1.15)
                        if slender:up=R(.658,1.488)
                        if loc:
                            tex='白槐' if R(0,1)<.497 else '槐叶'
                            if tex=='白槐':up=R(.74,1.52)
                        elif bloom:
                            tex=key if R(0,1)>.29 else '乔木'
                        else:tex='乔木'
                        origin=mixv(q0,q1,R(.32,1.00))
                        tilt=R(-1.3,1.3)
                        if tex=='白槐':tilt*=.214
                        tip(tex,origin,az,up,tip_size*R(.73,1.12),min(energetic,1.),tilt,
                            R(-.18,-.035) if hero else 0)
                    if (bloom or loc) and hero and q1[2]<(.75*h if loc else 2.86):
                        extra.append((q0,q1))
        if hero:
            rng.shuffle(extra)
            for p,q in extra[:(19 if bloom else 17)]:
                if bloom:
                    for i in range(4):
                        v=mixv(p,q,.25*i+.22)
                        w=add(v,mul(axis(i*1.71,R(-.7,1.1)),R(.047,.121)))
                        tube('树梢',v,w,.003,.0019,3)
                        if i==1:oval('蓓蕾',*w,.015,.015,.019,1,6,3)
                        else:flower(w,R(.024,.041))
                else:raceme(q,R(.19,.29))
def simple_tree(name,slim=False,evergreen=False):
    with group(name,TREE,asset=True,detail='far'):
        h=8.63 if not evergreen else 5.68
        ps=trunk(h*.81,.155,bend=.04)
        if evergreen:
            for j in range(70):
                a=j*2.4
                p=ps[min(len(ps)-1,j//9)]
                tip('柏',p,a,R(.19,1.2),1.57-j*.009,.9+j*.001,R(-.45,.45))
            return
        for i in range(16):
            a=i*2.4
            p=ps[2+int(.34*i)]
            q=add(p,mul(axis(a,R(.278,1.23)),R(1.48,2.84)*(.66 if slim else 1)))
            tube('树皮',p,q,.058,.013,5)
            for j in range(5):
                k='疏林' if j%3 else '乔木'
                tip(k,mixv(p,q,R(.53,1)),a+R(-1.97,1.97),R(-.23,1.47),
                    R(1.23,2.43)*(.79 if slim else 1),R(.75,.96),R(-1.57,1.57))
def small_assets():
    for i in range(3):
        with group('花灌木'+str(i),BUSH,asset=True,detail='bush'):
            for a in range(29):
                p=(R(-.2,.2),R(-.23,.23),R(0,.19))
                k='黄杨' if i!=2 or a%3 else '海棠'
                tip(k,p,R(0,tau),R(.084,1.65),R(.46,1.27),R(.71,1),R(-1.57,1.57))
        with group('草坪簇'+str(i),BUSH,asset=True,detail='grass',shadow=False):
            for j in range(4):
                p=(R(-.285,.285),R(-.285,.285),0)
                card('草丛',p,add(p,(.061,.038,R(.136,.31))),axis(R(0,tau),0),R(.31,.74),R(.71,1),j%2==0)
    with group('剑叶兰',BUSH,asset=True,detail='bush'):
        sword_leaves()
        col('苞萼',0,0,.032,.021,1.601,9,r2=.008)
        fl=random.Random(3945)
        for i in range(26):
            a=i*2.4;p=(0,0,.788+.0319*i)
            t=axis(a,.472+i*.023)
            b=add(p,mul(t,.237-i*.0063))
            tube('苞萼',p,b,.009,.004,4)
            for j in range(4 if i<8 else 3 if i<19 else 2):
                v=add(mixv(p,b,.624+j*.13),mul(axis(a+(j-1)*1.38,.19),.038))
                q=add(v,mul(axis(a+(j-1)*1.16,-fl.uniform(.883,1.461)),fl.uniform(.069,.113)))
                tube('苞萼',mixv(p,b,.803),v,.004,N=4)
                ivory_bell(v,q,fl.uniform(.025,.037),a+.84*j,i<18)
        for j in range(13):
            t=axis(j*2.4,.778)
            v=add((0,0,1.492+j*.01),mul(t,.084-j*.0042))
            oval('磁白',*v,.021,.021,.047,(.884,.858,.64),6,4)
    for j in range(3):
        with group(f'绿篱段{j}',BUSH,asset=True,detail='bush'):
            clipped_hedge(j)
            for m in range(25):
                p=(R(-.539,.539),R(-.349,.349),R(.646,.736))
                tip('黄杨',p,R(0,tau),R(.236,1.471),R(.23,.337),R(.856,1.),R(-1.4,1.4))
            for s in [-1,1]:
                for i in range(14):
                    p=(R(-.523,.523),s*.369,R(.096,.692))
                    tip('黄杨',p,s*pi/2+R(-1,1),R(.74,1.31),R(.23,.29),R(.61,.93),R(-.74,.74))
    with group('花瓣 · 海棠',BUSH,asset=True,detail='petals',shadow=False):
        for i in range(74):
            x,y=R(-1.25,1.25),R(-1.25,1.25);r=R(.006,.024)
            with at(x,y,R(.0,.005),R(0,pi)):
                face('落英',[(-r,-r*.25,0),(-r*.2,r*.78,0),(r*.94,r*.33,.002),(r*.71,-r*.5,0)],t=R(.8,1))
mat('树干 · 石灰水','dbd6c1','grey_plaster.jpg',1.33,.926,norm=.48)
def field_tree(name,h,spread):
    # A second, denser row behind the throwing sectors. The upper branches
    # are almost upright while the low limbs fork towards the open track.
    with group(name,TREE,asset=True,detail='tree'):
        ps=trunk(h*.93,.192,bend=.026,wash=not name.endswith('0'))
        az=R(0,tau)
        for i in range(15):
            n=2+int(5.4*i/15)
            p=ps[n]
            a=az+2.39996*i+R(-.36,.36)
            reach=spread*(1-.489*i/15)*R(.656,.966)
            rise=min(h-p[2]-.797,R(.98,2.845))
            if n==2:rise*=.6
            q=add(p,(reach*cos(a),reach*sin(a),rise))
            thick=.108-.0046*i
            limb=branch(p,q,thick,.015,6,3)
            for j in range(5):
                start=limb[1+j//2]
                angle=a+(-1)**j*R(.468,1.618)
                up=R(.176,1.194) if n>2 else R(.03,.76)
                end=add(start,mul(axis(angle,up),R(.765,1.591)))
                if end[2]>h-.7:end=(*end[:2],h-.7)
                fork=branch(start,end,.029,.006,5,2)
                for b in range(3):
                    a1=angle+(b-1)*1.214+R(-.691,.691)
                    e=R(-.638,1.25) if n>=3 else R(-.097,1.14)
                    source=fork[1] if b==0 else fork[-1]
                    tip_end=add(source,mul(axis(a1,e),R(.31,.681)))
                    tube('树梢',source,tip_end,.0086,.0031,4)
                    tint=min(1.,.68+.24*source[2]/h+R(.01,.135))
                    for k in range(4):
                        z=R(-.83,1.279) if source[2]>3.87 else R(-.124,1.18)
                        length=R(.94,1.57) if n>2 else R(.83,1.295)
                        tip('乔木',mixv(source,tip_end,k*.26+.22),a1+1.625*k,z,length,tint,R(-1.47,1.47),R(-.177,.139))

def assets():
    for j in range(3):
        leafy_tree(f'刺槐{j}','槐叶',R(7.84,9.48),R(3.23,4.20),R(.165,.242),True)
        crabapple(f'海棠{j}','海棠' if j!=1 else '海棠浅',R(4.41,5.26),R(1.84,2.41),R(.097,.149))
        leafy_tree(f'乔木{j}','乔木',R(7.28,9.11),R(3.01,3.67),.167,False)
        leafy_tree(f'毛白杨{j}','杨',R(11.6,13.1),R(1.36,1.85),.157,False)
        simple_tree(f'行道树{j}',j==1)
    leafy_tree('垂柳0','柳梢',8.11,3.42,.235)
    leafy_tree('垂柳1','柳梢',7.31,3.14,.225)
    simple_tree('侧柏0',evergreen=True)
    small_assets()
    hanging.build()
    for i,(h,width) in enumerate([(10.22,2.44),(11.21,2.23),(9.69,2.71)]):
        field_tree('场边大树'+str(i),h,width)


planted=[]
def tree(x,y,typ='乔木',s=1.,vary=.1,separate=5.2,protect=False):
    if separate>0 and any((px-x)**2+(py-y)**2<separate**2 for px,py,k in planted):return
    if protect:
        if 662<x<885 and (478.79<y<500.54 or 655.61<y<681):return
        if 806.12<x<826.6 and 502<y<564:return
        if 806.88<x<825.33 and 596<y<661:return
        if beside((x,y),.42):return
        # Protect the paved platforms as well as their columns and benches.
        if 747.3<x<781.92 and 537.32<y<551.4:return
        if 721.9<x<795.35 and 678.1<y<711.73:return
        if 770.8<x<785.9 and 429.64<y<451.94:return
        if hypot(x-734.15,y-631.94)<17.86 or hypot(x-760.58,y-735.12)<29.37:return
        if hypot(x-780.3,y-708)<7.54 or (828.85<x<869.17 and 611.26<y<620.1):return
        if 767<x<876 and 401<y<466:
            if 860.25<x<868.89 and 408.2<y<454:return
            if 825<x<865 and 409.56<y<419.17:return
            if 767.8<x<803 and 409.47<y<417.2:return
            if (x-857.48)**2+(y-455.96)**2<49 or (x-785.03)**2+(y-442.4)**2<47:return
        for xx,yy,w,d,c,u,kind,*_ in geom.walls:
            dx=X(x)-xx;dy=Y(y)-yy
            if abs(dx*c+dy*u)<w+.29 and abs(dy*c-dx*u)<d+.29:return
    idx=0 if typ=='侧柏' else rng.randrange(2 if typ=='垂柳' else 3)
    name=typ+str(idx)
    t=s*R(1-vary,1+vary);sz=t*R(.907,1.07)
    tint=choose([(1,.97,.85),(.97,1,.94),(.91,.94,.84),(.94,.97,.95),(1.,1.,.98)])
    if typ=='海棠':tint=(1.,R(.91,1),R(.89,1))
    theta=R(-pi,pi)
    if x<545 and 185<y<348 and beside((x,y),.38):return
    if 432<x<449.39 and 330.1<y<339:return
    if 343<x<354 and 267<y<277:return
    if 478<x<490.6 and 265<y<274:return
    # Keep the view into the five-column garden open from its south path.
    if protect and 741.<x<754.9 and 641.2<y<652.1 and typ=='乔木':
        x,y=755.19,632.83
    place(name,*P(x,y,.019),theta,(t,t,sz),tint)
    if typ=='刺槐' and 497<y<663:
        hanging.arrange(x,y,forks[name],theta,t,sz)
    r={'刺槐':.204,'乔木':.153,'垂柳':.236,'毛白杨':.157,'场边大树':.21,'海棠':.121}.get(typ,.152)*t
    solid(X(x),Y(y),r*2.1,r*2.1,'trunk')
    planted.append((x,y,typ))
    if typ=='海棠':
        for j in range(4):
            a=R(0,tau);rr=R(.53,2.08)
            u=x+rr*cos(a)/S;v=y+rr*sin(a)/S
            h=.175 if beside((u,v),0) else .117
            place('花瓣 · 海棠',*P(u,v,h),a,R(.7,1.22))
def row(x0,y0,x1,y1,n,kinds=('行道树',),scale=1,jitter=.68,protect=False):
    for u,v in zip(seql(x0,x1,n),seql(y0,y1,n)):
        tree(u+R(-jitter,jitter),v+R(-jitter,jitter),choose(kinds),scale,protect=protect)
def shrub(x,y,w=1.,z=1,flower=False):
    typ='花灌木'+str(2 if flower else rng.randrange(2))
    angle=R(0,pi)
    tint=R(.79,.98),R(.77,.99),R(.79,.94)
    if not (829.66<x<836.28 and 721.2<y<726.11) and not on_lecture_steps(x,y):place(typ,*P(x,y,.093),angle,(w,w,z),tint)
def hedge(x0,y0,x1,y1,height=.95,width=1.3):
    l=hypot(x1-x0,y1-y0)*S;num=max(1,round(l))
    a=atan2(y1-y0,x1-x0);h=height/.863;d=width/.88
    for i in range(num):
        x=mix(x0,x1,(i+.5)/num);y=mix(y0,y1,(i+.5)/num)
        place(choose(['绿篱段0','绿篱段1','绿篱段2']),*P(x,y,.08),a,(l/num+.015,d,h*R(.966,1.051)),R(.78,1.))
    hitline(P(x0,y0),P(x1,y1),width*.935,'hedge')
def court_planting():
    # Shade walk. The courts have trimmed hedge segments with openings.
    for y0,y1,n in [(502.3,535.3,4),(548,580.2,4),(596,615,3),(626.6,649,3)]:
        hedge(623.66,y0,623.66,y1,.82,1.77)
        row(623.7,y0+1.62,623.7,y1-1.17,n,['刺槐'],.762 if y0<570 else .907,.32)
        for y in seql(y0,y1,round((y1-y0)/2.11)):
            shrub(R(620.7,621.35),y,.62,.62)
    for y0,y1 in [(502,526),(531,561),(604,624),(633,654)]:
        hedge(652.4,y0,652.4,y1,.85,1.19)
    row(657.94,502,659.43,550.63,6,['毛白杨'],.591,.65)
    row(657.4,605,656.7,652,5,['乔木','刺槐'],1.02,.75)
def planting_design():
    with assembly('33'):court_planting()
    tree(666.45,606.21,'海棠',.94)
    tree(668.4,652,'海棠',1.10)
    tree(654.21,685.4,'刺槐',1.16)
    tree(624.3,678.42,'刺槐',1.11)
    for x,y in [(667,500),(687,503),(676,509),(711,499),(728,507),(746,514),(798,508),(831,510),(840,552),(876,530)]:
        tree(x,y,'海棠',R(.81,1.06),protect=True)
    # Entrance vistas: leave the school inscription and the centre portico unobstructed.
    # The gate photographs show the lower storeys unobstructed. Keep the
    # small clipped shrubs in four long beds, leaving the centre of the plaza vacant.
    for a,b in [(416,479.4),(502.58,563.15),(600,654.1),(689.84,749.01)]:
        for u in (926.41,943.43):
            hedge(u,a+2.82,u,b-2.87,.57,.767)
        for v in (a+.917,b-.941):
            hedge(928.69,v,941.28,v,.571,.664)
        for j,v in enumerate(seql(a+6.3,b-6.4,round((b-a)/13.08))):
            x=R(933.07,936.25)
            if j==0 or j==3:
                tree(x,v,'侧柏',.444 if b<=655 else .524)
            else:
                shrub(x,v,R(1.311,1.773),R(1.574,2.623),False)
            for t in (-1,1):
                shrub(x+3.238*t,v+R(-1.367,1.382),R(.627,.974),R(.693,1.116),False)
        for v in seql(a+3.61,b-3.537,round((b-a)/3.92)):
            shrub(R(928.32,941.36),v,R(.364,.717),R(.372,.746),R(0,1)<.061)
    # Library and the north garden
    for x,y in [(700,413),(747.72,463.27),(768.41,424.2),(699,467),(747,472),(769.3,468),(792,466),(806,465),
                (827,473),(862,464),(777.54,425.18),(822,402.7),(746,510),(791,531),(832.5,502.1),(862,509),
                (829.1,550.28),(784,552),(776,606.9),(771,641),(761.08,649.89),(722,651),(702,653),(840,647),
                (861,651),(827,641),(842,625.9),(810,687),(797,701),(734.14,702.15),(795.61,720.41),(726,723),
                (677,678),(711.4,687),(712.64,640.88),(759,690),(655,784),(466,335)]:
        tree(x,y,'海棠',R(.86,1.14),protect=True)
    for x,y in [(776.45,415.27),(791.67,459.14),(807.3,452.81),(817.41,420.36),(824,455.16),
                (848.4,415.07),(854.67,466.73),(865.4,466.55),(691.93,432.41),(877,525),(822,630),(737,751)]:
        tree(x,y,'毛白杨' if x<777 and y<420 else '垂柳',R(.77,1.12)*(.664 if x<700 else 1.),protect=True)
    for x,y in [(710.66,467.76),(738,467.9),(745.5,426.76),(706,423),(716,417),(735,419),(750,452.76)]:
        place('剑叶兰',*P(x,y,.118),R(0,pi),R(.66,1.19))
    row(656,451,656,475,3,['乔木','侧柏'],.78)
    for x0,x1 in [(666,699),(706,744),(781.6,803),(818,868)]:
        hedge(x0,478.8,x1,478.8,.63,.87)
    for yv in [503.3,654.48]:
        for x0,x1 in [(667,692),(744,781),(830,870)]:
            height=R(.61,.81)
            if yv==503.3 and x0==744:
                # Leave an opening where the winding path to the long pavilion joins the avenue.
                hedge(x0,yv,757.18,yv,height,.97)
                hedge(764.61,yv,789.,yv,height,.97)
            elif yv==654.48 and x0==744:
                hedge(753.16,yv,790.16,yv,height,.97)
            else:hedge(x0,yv,x1,yv,height,.97)
    for p in [(729.4,407.84,744.1,407.84),(803.5,504,803.5,541),(875,540,875,559),
              (744,555,789,555),(830,556,857,556),(758,604,789,604),(828,604,857,604),
              (751.63,681.83,756.17,681.83),(812,684,862,684),(713,695,713,731.61),(713,746,713,769.62),
              (765,469.4,775.22,469.4),(780.84,469.4,787,469.4)]:
        hedge(*p,R(.53,.88),.91)
    for p in [(755,531),(737,512),(762,510),(788,505),(801,537),(862,533),(844,519),(830,531),
              (696,619),(703,611),(713,622),(789,612),(722.2,614.8),(765,619),(788,636),(839,608),
              (828,628),(856,624),(868,647),(743,694),(772,697),(800,723),(845.26,722.38),(855,715),
              (864,692),(766.25,705.32),(775.4,699.53),(788.22,758.71),(750,758),(731,768),(677,636),(680,609),
              (653,421),(653,469),(661,458),(704,411),(692.47,410.09),(774,470),(788,414),(794,464),
              (857,469),(864,419),(822,465),(824,403),(801,405),(772,450)]:
        tree(*p,choose(['乔木','乔木','侧柏','毛白杨']),R(.71,1.059),protect=True)
    with assembly('N2'):hedge(775.49,407.54,802.12,407.54,.813,.91)
    library_beds()
    a_court_beds()
    # Quieter corners, residence zone and windbreaks. Filled using instanced, less dense trees.
    row(191,138.17,305,145.37,13,['行道树'],.83,.59)
    row(306,145.61,358,156.43,6,['行道树'],.731,.37)
    row(361,154.64,405.92,168.81,6,['乔木'],.89,.381)
    row(190,149,199,345,22,['行道树'],.92)
    row(249,221.49,439,222.17,26,['行道树','毛白杨'],.79,.73)
    row(256,271.31,523,271.77,27,['行道树','海棠','行道树','行道树'],.81,.63)
    with assembly('23'):row(326,336,514,336,22,['场边大树','场边大树'],.98,.7)
    row(249,302,249,343,6,['行道树','毛白杨'],.83)
    row(520,276,850.71,317.74,36,['行道树'],.89,1.11)
    row(664,312.33,763,314.77,11,['行道树','毛白杨'],.93)
    row(791.32,320.59,911,325.1,13,['行道树','毛白杨'],.91)
    row(223.5,411,226,689,25,['行道树'],.96)
    row(320,711,356,712,5,['行道树','乔木'],.94)
    row(474,712,507,712,5,['行道树'],.85)
    row(361,720.96,392.3,721.44,5,['场边大树'],.973)
    row(451,723.63,498.9,723.55,7,['场边大树'],.911)
    row(236,778,341,782,12,['行道树'],.82)
    row(376,792,509,792,13,['行道树'],.89)
    row(517.46,719,517.46,742.7,4,['行道树'],.839)
    row(517.46,767.31,517.46,785.61,3,['行道树'],.832)
    row(650.58,318,650.58,460,13,['毛白杨','乔木'],.919,.312,True)
    row(524.71,370,524.21,448,8,['行道树','毛白杨'],1)
    for a,b in [(370,455),(473,507),(545,654),(675,695)]:
        row(523.55,a,523.78,b,round((b-a)/9.4)+1,['乔木','毛白杨'],1.08,.41)
    row(629,688,628,787,11,['乔木','毛白杨'],.97)
    row(652,705,652,786,8,['行道树','乔木'],.95)
    row(714.73,706,714.73,766,7,['行道树','毛白杨'],.87)
    row(657,790.77,772,790.87,13,['行道树'],.86,.93)
    for x,y,w,d,n in [(256,302,54,42,24),(238,417,22,259,33),(351,721,23,53,14),
                       (755,518,46,41,10),(824,501,43,51,10),(822,605,48,47,10),(738,611,49,43,11),
                       (744,685,31,32,6),(817,695,55,24,8),(856,445,21,31,7)]:
        for _ in range(n):tree(x+R(0,w),y+R(0,d),choose(['侧柏','乔木','行道树']),R(.6,1.05),protect=True)
    import district
    # Both rows follow the embankment with a gap at the bridge.
    for i in range(65):
        v=323+7.42*i
        for u in (R(12.3,17.65),R(101.4,106.8)):
            if abs(v-439)<9.4:continue
            x=district.bank(v)+u
            place('行道树'+str(i%3),*district.W(x,v,-.22),R(0,tau),R(.88,1.17),.96,WORLD)
    for x in seql(103,957,77):tree(x,818,'行道树',1.04)
    for x in seql(138,913,56):
        place('行道树'+str(rng.randrange(3)),*P(x,889,-.41),R(0,tau),R(.97,1.182),.96,WORLD)
    for x in seql(577,941,32):tree(x,268+.153*(x-612),'行道树',.97)
    row(181,206,204,791,43,['行道树'],1.04)
    row(781,709,783,735,3,['行道树'],.81,.37,True)
def on_lecture_steps(x,y):
    return (696.24<x<713.31 and 510.12<y<529.4) or (644.3<x<663.9 and 564.98<y<581.22)

def understory():
    for x0,y0,x1,y1 in gardens:
        area=(x1-x0)*(y1-y0)*S*S
        for i in range(min(270,round(area*.52))):
            x=R(x0+.29,x1-.29);y=R(y0+.32,y1-.32)
            if 769.1<x<869 and 405<y<461:continue
            if 720.2<x<795.56 and 678.01<y<712.6:continue
            if 747<x<782 and 537.1<y<551.4:continue
            if 373<x<460 and y>705 and y<724.7:continue
            if (709.9<x<747.9 and 771.83<y<783.93) or (829<x<869 and 612<y<619) or hypot(x-780.3,y-708)<6.:continue
            if hypot(x-726.9,y-445.8)<20.29 or hypot(x-760.58,y-735.12)<31.66 or hypot(x-734.15,y-631.94)<17.86:continue
            if beside((x,y),.124):continue
            if rng.random()<.166:
                shrub(x,y,R(.64,1.17),R(.41,.92),rng.random()<.11)
            else:
                variety=rng.randrange(3)
                angle=R(0,tau);scale=R(.54,1.26)
                if not on_lecture_steps(x,y):
                    place('草坪簇'+str(variety),*P(x,y,.108),angle,scale)
    for x,y,k in planted:
        if 224<x<950 and 193<y<797 and k not in ['行道树','侧柏']:
            for i in range(rng.randrange(3,7)):
                u=x+R(-1.91,1.91);v=y+R(-1.91,1.91)
                if not beside((u,v),.25) and any(x0+.32<u<x1-.32 and y0+.32<v<y1-.32 for x0,y0,x1,y1 in gardens):
                    variety=rng.randrange(3)
                    angle=R(0,pi);scale=R(.71,1.48)
                    if not on_lecture_steps(u,v):
                        place('草坪簇'+str(variety),*P(u,v,.028),angle,scale)
def spring():
    assets()
    rng.seed(5119)
    planting_design()
    paths.append((P(769.16,413.31)[:2],P(802.18,413.31)[:2],1.657))
    paths.extend([(P(864.66,413.86)[:2],P(864.66,453)[:2],1.86),
                  (P(826.23,415.54)[:2],P(864.6,415.54)[:2],1.69),
                  (P(857.4,455.96)[:2],P(858.,456.)[:2],2.614),
                  (P(830.4,615.76)[:2],P(867.76,615.76)[:2],1.468),
                  (P(780.3,708)[:2],P(780.3,708)[:2],2.61),
                  (P(713.15,777.88)[:2],P(744.19,777.88)[:2],2.41),
                  (P(785.03,442.4)[:2],P(780.5,448.08)[:2],2.46)])
    understory()
    with assembly('N4'):bank_planting()
    with assembly('N6'):by_veranda()
    with assembly('S6'):willow_garden()
    banks.flower_groups()
    flower_path()
    malus.detail(forks)
    with assembly('33'):
        arching_shade()
        locust_garlands()
        import locust_limb
        locust_limb.build()
    residence_beds()
    approach_trees()
    import flowerbeds
    flowerbeds.build()
    import avenue
    avenue.build()
    import ivy
    ivy.build()
    with assembly('S2'):
        before=rng.getstate()
        rng.seed(36529)
        for x,y,t in [(727.82,609.76,.739),(734.82,608.03,.675),(749.03,607.61,.771)]:
            tree(x,y,'乔木',t,.084,4.2,True)
        hedge(714.59,605.92,739.51,605.92,.877,1.026)
        hedge(749.23,605.92,756.75,605.92,.791,.989)
        for i in range(18):
            x=(R(723.31,734.66) if i<12 else R(749.45,753.91))
            shrub(x,R(607.46,608.62),R(.758,1.143),R(.628,.884))
        rng.setstate(before)
    with assembly('23'):
        rng.seed(200329)
        for u,v in [(311,349),(322,350),(334,349),(347,349),(357,349),(368,349),(379,348.1),(389,347.2),
                    (447.1,349.27),(457,350),(468,350),(479,350.45),(490.5,350),(501.12,351),(511.76,351)]:
            tree(u,v,'场边大树',.94,vary=.121)
        with group('23  北弯道 · 沿跑道树池',SPORT):
            for u,v,k in planted:
                if k!='场边大树' or v<341:continue
                with at(*P(u,v)):
                    rect('土',0,0,1.601,1.602,.038,.912)
                    step(0,0,1.804,1.804,.065)
                    for m in range(4):
                        with at(a=m*pi/2):
                            for i in (-1,1):
                                box('路边',.427*i+.048,.839,.002,.841,.126,.074,R(.83,.968))
                            for j in range(3):
                                place('草坪簇'+str(j%2),R(-.713,.705),R(.584,.745),.045,R(0,tau),R(.26,.49))
                            for j in range(6):
                                with at(R(-.735,.746),R(.248,.766),.045,R(0,tau)):
                                    oval('老叶',0,0,0,R(.016,.049),.015,.004,R(.41,.835),5,3)

def flower_path():
    # Keep the entrances to the library and bridge in view. Smaller and
    # older trees are staggered on the approach to the northern arch.
    rng.seed(99211)
    for x,y,s,t in [(674.28,470.7,1.193,.927),(688.33,470.6,.981,1.012),
                    (712.3,471.07,1.094,.873),(730.84,470.43,1.248,.779),
                    (786.09,466.09,.93,.99),(799.18,471.18,1.115,.895),
                    (817.73,471.02,.976,.924),(848.32,470.11,1.198,.788),
                    (677.36,501.97,.878,.976),(696.38,500.94,1.026,.918),
                    (706.1,501.42,1.204,1.),(749.18,502.74,.913,.934),
                    (770.81,501.64,1.17,.903),(781.4,502.12,.806,.882),
                    (799.3,501.27,1.17,.924),(841.16,501.87,1.192,.868),
                    (856,502.03,1.07,.943)]:
        y+=4.54
        j=len(locations)
        tree(x,y,'海棠',s,.069,6.01,True)
        if len(locations)==j:continue
        site=locations[j]
        if site[0].startswith('海棠'):
            site[7]*=R(.882,1.04)
            site[8:11]=list(palette((1.,t,.91+.081*(t-.88))))
        for a in seql(-.63,4.957,6):
            v=(x+cos(a)*R(1.03,1.46),y+sin(a)*R(1.79,2.26))
            if not beside(v,.38):
                place('草坪簇'+str(rng.randrange(3)),*P(*v,.102),a,R(.849,1.364))
    # A loose line of fallen petals gathers along the kerb. A few get
    # carried across the path. Face placement follows the pavement levels.
    for n in range(3):
        with group('海棠 · 路边花雨'+str(n),BUSH,asset=True,detail='petals',shadow=False):
            for j in range(136):
                x=R(-1.18,1.18)
                y=R(-1.1,1.1)*R(.09,.721)
                with at(x,y,R(.0001,.0032),R(0,tau)):
                    l=R(.011,.026);w=l*R(.391,.711)
                    t=choose([(1.,.713,.734),(1.,.862,.838),(.996,.664,.693),(.988,.781,.799)])
                    p=(-l*.51,0,0);q=(l*.48,0,l*.16)
                    for s in [-1,1]:
                        face('落英',[p,(.03*l,s*w*.69,l*.076),(.358*l,s*w*.781,l*.231),q],t=t)
    for j in range(88):
        u=R(665.5,873.58)
        if 751.7<u<768.6 or 803.8<u<817.8:continue
        v=R(481.84,482.94)+R(0,4.92)*R(0,1.)**3
        if j%4==1:v=979.08-v
        place('海棠 · 路边花雨'+str(j%3),*P(u,v,.0266),R(-.387,.39),(R(.638,1.37),R(.483,1.4),1.))
    flowering_boughs()

def flowering_boughs():
    # A strong branch with the same fork as the tree. Real rosettes break
    # into lighter sprays at a distance. The hanging buds remain volumetric.
    rng.seed(71101)
    stocks=[]
    for i in range(3):
        name='海棠 · 探路枝'+str(i)
        sites=[]
        with group(name,TREE,asset=True,detail='shadebranch'):
            reach=R(3.43,4.21)
            spine=[(0,0,0)]
            for j in range(1,12):
                t=j/11
                spine.append((reach*t+.07*sin(t*9),.31*sin(t*7+i)+R(-.057,.061),
                              3.915*t-2.704*t*t+R(-.112,.118)))
            malus.shoot(spine,[.054*(1-k/11)**1.4+.0055 for k in range(12)],8)
            trimmed=random.Random(961+i)
            tr=trimmed.uniform
            for j in range(3,12):
                p=spine[j];a=(-1)**j*R(.44,1.573)
                q=add(p,mul(axis(a,R(-.18,.482)),R(.689,1.331)))
                mid=add(mixv(p,q,.566),(R(-.061,.069),R(-.053,.063),R(.052,.161)))
                malus.shoot([p,mid,q],[.022,.0113,.0049],6)
                for m in range(7):
                    base=mixv(mid,q,m/6.)
                    ray=a+(-1)**m*R(.521,1.37)
                    end=add(base,mul(axis(ray,R(-.508,.684)),R(.317,.776)))
                    tube('海棠 · 枝节',base,end,.007,.0028,4)
                    for k in range(4):
                        pos=mixv(base,end,R(.275,.978))
                        tip('海棠' if k%3 else '海棠浅',pos,ray+R(-1.87,1.934),R(-.54,1.27),
                            R(.452,.835),R(.913,1.),R(-1.45,1.49),R(.056,.129))
                    for k in [-1,1]:
                        pos=mixv(base,end,R(.57,.933));ang=ray+R(.671,1.7)*k
                        last=add(pos,mul(axis(ang,R(-.673,.591)),R(.081,.237)))
                        tube('海棠 · 枝节',pos,last,.0027,.0013,4)
                        flower(last,R(.021,.034))
                        if m%2==0 and j>=7 and k==1:sites.append((last,ang))
                # Slender spurs bend under the weight of the hanging rosettes.
                if j>=7:
                    for side in [-1,1]:
                        pt=p if side==1 else mid;phi=a+side*tr(.25,1.18)
                        spread=tr(.437,.726);dip=tr(.284,.556)
                        twigs=[pt]
                        for n in range(1,6):
                            f=n/5
                            next=(pt[0]+spread*f*cos(phi+tr(-.082,.08)),
                                  pt[1]+spread*f*sin(phi+tr(-.091,.086)),
                                  pt[2]-dip*(1.628*f-.681*f*f)+tr(-.042,.045))
                            twigs.append(next)
                            if n>=2:
                                theta=phi+(-1)**n*tr(.54,1.569)
                                offset=mul(axis(theta,tr(-.44,.76)),tr(.047,.133))
                                stem=add(next,offset)
                                tube('海棠 · 枝节',next,stem,.0027,.00126,4)
                                sites.append((stem,theta))
                        malus.shoot(twigs,[.0069,.0061,.0051,.0042,.0031,.0017],6,'海棠 · 枝节')
        stocks.append((name,sites))
    trees=[s for s in locations if s[0] in ('海棠0','海棠1','海棠2')]
    for j,s in enumerate(trees):
        u=s[1]/S+580;v=s[2]/S+490
        if not (661<u<873 and (467.42<v<479.84 or 501.54<v<509.04)):continue
        if u==747 or u==745.62:continue
        px,py,pz=forks[s[0]];theta=s[4]
        x=s[1]+(px*cos(theta)-py*sin(theta))*s[5]
        y=s[2]+(px*sin(theta)+py*cos(theta))*s[6]
        h=pz*s[7]+s[3]
        angle=(pi/2 if v<490 else -pi/2)+R(-.566,.55)
        size=R(.903,1.233)
        key,sprays=stocks[j%3]
        height=max(.787,min(1.409,(2.948-h)/1.261))
        place(key,x,y,h,angle,(size,size,height),(1.,R(.911,1.),R(.938,1.)))
        with at(x,y,h,angle):
            close=random.Random(j+76213)
            for p,a in sprays:
                if close.random()<.121 or p[2]*height+h<2.:continue
                place('海棠花簇 · '+str(close.randrange(1,7)),p[0]*size,p[1]*size,p[2]*height,
                      a+close.uniform(-.61,.61),close.uniform(.958,1.288))
        if v<479.54 and u!=827:
            for k in range(12):
                place('花瓣 · 飘落'+str(k%3),x+R(-1.73,1.77),y+R(1.339,3.87),R(.223,3.211),R(0,tau),R(.836,1.367))

def bank_planting():
    # The photos show a thick willow screen behind the inscribed stone and
    # untrimmed sedges around the shallow bank. Keep the bridge approach clear.
    rng.seed(370731)
    for j in range(2):
        leafy_tree('岸柳'+str(j),'柳梢',8.18 if j else 7.65,3.12 if j else 3.46,.218)
    rng.seed(681442)
    for x,y,s in [(782.65,403.14,.812),(800.05,405.23,.715),(816.4,416.7,.914),(818.87,454.9,.89),
                  (841.74,465.1,1.024),(867.92,466.18,.886)]:
        i=len(locations)
        tree(x,y,'垂柳',s,.071,4.8,True)
        if len(locations)>i:
            groupref=locations[-1]
            groupref[0]='岸柳'+groupref[0][-1]
            groupref[4]=(1.04 if x<795 else -1.03) if y<412 else (-.93 if y<420 else pi+.36)
    for k in range(3):
        with group('水岸 · 莎草'+str(k),BUSH,asset=True,detail='grass'):
            for blade in range(55):
                a=blade*2.4+R(-.38,.38)
                h=R(.21,.61) if k==1 else R(.14,.373)
                w=R(.003,.011)
                bend=R(.077,.528)
                tip=R(.14,.66)*bend
                root=R(.01,.108)
                lateral=R(-.22,.22)
                sy=(R(.511,.72),R(.564,.68),R(.255,.436)) if blade%7==2 else (R(.301,.54),R(.49,.69),R(.164,.38))
                sy2=tuple(x*.51 for x in sy)
                with at(a=a):
                    p=(root,0,-.036);m=(root+bend*.17,.051*lateral,h*.54)
                    n=(root+bend*.48,.39*lateral,h*.95-tip*.22)
                    q=(root+bend,lateral,h-tip)
                    def edge(p,t):return (p[0],p[1]+t,p[2])
                    face('磁白',[edge(p,w*.47),edge(p,-w*.47),edge(m,-w),edge(m,w)],cols=[sy2,sy2,sy,sy])
                    face('磁白',[edge(m,w),edge(m,-w),edge(n,-w*.72),edge(n,w*.72)],t=sy)
                    face('磁白',[edge(n,w*.72),edge(n,-w*.72),q],t=sy)
    for x,y in [(782.2,417.7),(789.5,415.8),(794,415.7),(798.6,416.6),(801,417.3),
                (802.4,418.3),(805,418.5),(815.61,417.82),(821.63,417.14),(863.2,433.9),
                (864.11,446.77),(854,451.02),(839.4,460.77),(832.53,463.16),(826,461.08),
                (821.16,457.59),(817.6,453.22),(815.21,450.45),(803.05,450.16),(787,456.98),
                (786.7,451.21),(789.19,452.4),(778.69,427.12),(783.13,432.59)]:
        for j in range(rng.randrange(5,12)):
            u=x+R(-2.4,2.1);v=y+R(-1.02,1.01)
            if 806.6<u<813.4 or beside((u,v),.12):continue
            place('水岸 · 莎草'+str(j%3),*P(u,v,.154),R(0,tau),R(.571,1.042))
            if j<2:shrub(u,v,R(.48,1.24),R(.348,.78))
    for u,v in [(783.41,407.51),(790.3,407.54),(800.3,407.77),(802.19,409.77),(815.93,412.12),
                (825.62,460.91),(831.81,463.5),(858.4,452),(848.6,452.37),(789.65,459.42),
                (779.06,429.08),(773.61,451.2),(783.71,416.63),(789.7,416.9),(803.37,416.91)]:
        shrub(u,v,R(.879,1.61),R(.61,1.23),False)

def by_veranda():
    rng.seed(371223)
    for a,b in [(416.62,427.87),(441.09,451.62)]:
        hedge(869.94,a,869.94,b,.68,.91)
        for t in seql(a+.15,b-.46,7):
            shrub(871.05+R(-.57,.22),t,R(.84,1.23),R(.72,1.261),t>b-2)
    for u,v in [(829.2,419.28),(833.6,419.72),(837.32,419.37),(846.92,419.6),
                (850.93,419.75),(855.24,420.72),(857.76,422.36),(860.47,420.37),
                (860.7,424.23),(860.11,445.39),(857.71,448.7),(854.15,449.12)]:
        for j in range(4):
            x=u+R(-1.62,1.43);y=v+R(-1.1,1.03)
            if beside((x,y),.26):continue
            shrub(x,y,R(.73,1.23),R(.531,1.079),j==0 and u>855)
        place('水岸 · 莎草1',*P(u,v,.168),R(0,2.1),R(.66,1.37))

def arching_shade():
    # Branches from the court edge project towards the pavement. The more
    # distant sprays use a small folded pod, a tiny calyx and a pale wing.
    rng.seed(84215)
    for j in range(3):
        name='槐荫 · 横枝'+str(j+1)
        with group(name,TREE,asset=True,detail='shadebranch'):
            length=R(4.81,6.011)
            v=R(-1.14,1.18)
            h=R(.917,1.68)
            spine=[(0.,0.,0.)]
            for i in range(1,12):
                t=i/11
                spine.append((t*length,v*t+.205*sin(6.*t)+R(-.091,.096),t*h+2.621*t*(1.-t)+R(-.087,.092)))
            malus.shoot(spine,[.093*(1.-k/11)**1.39+.008 for k in range(12)],8,'树皮')
            for k in range(4,12):
                p=spine[k]
                side=(-1)**k
                ang=R(.693,1.391)*side
                l=R(.594,1.663)
                q=add(p,mul(axis(ang,R(-.144,.562)),l))
                knee=add(mixv(p,q,.519),(R(-.117,.131),R(-.123,.084),R(.04,.163)))
                malus.shoot([p,knee,q],[.018,.0135,.0058],6,'树梢')
                for i in range(6):
                    ray=ang+(-1)**i*R(.58,1.326)
                    a=mixv(knee,q,.4+.118*i)
                    b=add(a,mul(axis(ray,R(-.33,.46)),R(.243,.718)))
                    tube('树梢',a,b,.007,.00288,4)
                    for tilt in [-.648,.395]:
                        tip('白槐' if i%3 else '槐叶',b,ray+tilt,R(.164,.944),R(.748,1.05),R(.75,.951),tilt,.091)
                    if i%2==1:
                        origin=mixv(a,b,.784)
                        hang=R(.197,.32)
                        for m in range(2):
                            dx=R(-.073,.074);dy=R(-.058,.103)
                            end=add(origin,(dx,dy,-hang*(.874 if m else 1.)))
                            tube('嫩萼',origin,end,.00181,.00079,3)
                            for l0 in range(14):
                                t=(l0+.051)/14
                                A=2.39*l0+ray;cb=cos(A);sb=sin(A)
                                base=mixv(origin,end,.135+.865*t)
                                w=(.014-.007*t)*R(.818,1.24)
                                u=add(base,(cb*w,sb*w,-.006))
                                tip0=add(base,(cb*w*2.731,sb*w*2.731,-w*2.86))
                                lateral=(-sb*w,cb*w,0.)
                                side1=add(u,lateral);side2=sub(u,lateral)
                                bow=add(u,(cb*w,sb*w,w*.536))
                                face('白蕊',[base,side1,tip0,bow],t=.997)
                                face('槐瓣',[base,bow,tip0,side2],t=.945)
                                face('白蕊',[base,side2,tip0,side1],t=.934)
        # Each branch has an independent silhouette, without extra trunk meshes.
    trees=[s for s in locations if s[0].startswith('刺槐') and Y(493)<s[2]<Y(657)]
    for k,s in enumerate(trees):
        px,py,pz=forks[s[0]];theta=s[4]
        x=s[1]+(px*cos(theta)-py*sin(theta))*s[5]
        y=s[2]+(px*sin(theta)+py*cos(theta))*s[6]
        h=pz*s[7]+s[3]
        angle=(0 if x<X(640) else pi)+R(-.481,.489)
        scale=R(.856,1.13)
        place('槐荫 · 横枝'+str(1+k%3),x,y,h,angle,(scale,scale,R(.891,1.194)),R(.93,1.))


def locust_garlands():
    # Long low limbs on the sports side, interrupted at the court entrances.
    # Only the sprays closest to the eye use a full mesh for each blossom.
    rng.seed(9231)
    where=[(658.31,561.24,.777),(656.01,601.04,.939)]
    for x,y,s in where:
        tree(x,y,'刺槐',s,.043,4.41,True)
    for v in range(3):
        name='刺槐 · 垂序'+str(v)
        with group(name,TREE,asset=True,detail='flowering'):
            for j in range(4):
                a=j*2.4;d=R(.151,.311)
                p=(0.,0.,0.);q=mul(axis(a,R(-.313,.376)),d)
                tube('嫩萼',p,q,.0023,.0009,4)
                hanging.pinnate(mixv(p,q,.673),a,R(-.43,.81),R(.203,.353),R(.795,1.245))
                hanging.cascade(q,R(.174,.292),a)
                if j==1:hanging.cascade(mixv(p,q,.631),R(.151,.241),a+.81)
        with group('槐荫 · 浅色花束'+str(v),TREE,asset=True,detail='bank'):
            for i in range(5):
                angle=i*2.41
                ep=mul(axis(angle,R(-.383,.208)),R(.083,.24))
                tube('嫩萼',(0,0,0),ep,.00271,.00162,4)
                length=R(.149,.31)
                end=add(ep,(R(-.039,.041),R(-.037,.029),-length))
                tube('嫩萼',ep,end,.00173,.00069,3)
                for j in range(17):
                    t=(j+1)/17
                    p=mixv(ep,end,.082+.918*t)
                    a=j*2.4+i*.42
                    w=R(.021,.033)*(.946-t*.46)
                    e=axis(a,-.562-.16*t)
                    b=mul(axis(a+pi/2,0),w*.46)
                    q=add(p,mul(e,1.327*w));mid=add(p,mul(e,w*.719))
                    d=add(mid,(0,0,.412*w));l=add(mid,b);rr=sub(mid,b)
                    face('白蕊',[p,l,q,d],t=.981)
                    face('槐瓣',[p,d,q,rr],t=.967)
                    face('槐瓣',[p,rr,q,l],t=R(.816,.933))
    stock=[]
    for v in range(4):
        key='槐荫 · 舒枝'+str(v)
        points=[]
        with group(key,TREE,asset=True,detail='shadebranch'):
            reach=R(5.43,6.728)
            up=R(1.55,2.187)
            curve=R(-.87,1.04)
            spine=[(0.,0.,0.)]
            for j in range(1,14):
                t=j/13.
                height=up*t+.84*sin(pi*t)+R(-.117,.124)
                spine.append((t*reach,curve*t+.26*sin(pi*t*2.41)+R(-.073,.114),height))
            malus.shoot(spine,[.1*(1.-k/13)**1.48+.006 for k in range(14)],8,'树皮')
            for j in range(4,14):
                p=spine[j]
                a=(-1)**j*R(.718,1.78)
                l=R(.973,1.771)
                q=add(p,mul(axis(a,R(-.788,.227)),l))
                mid=add(mixv(p,q,.546),(R(-.114,.18),R(-.113,.108),R(.15,.312)))
                malus.shoot([p,mid,q],[.026,.0144,.00465],6,'树皮')
                for it in range(9):
                    start=mixv(mid,q,it/8.)
                    az=a+(-1)**it*R(.51,1.619)
                    end=add(start,mul(axis(az,R(-.64,.582)),R(.493,1.176)))
                    tube('树梢',start,end,.0082,.00282,5)
                    for k in range(4):
                        angle=az+R(-1.317,1.65)
                        twig=mixv(start,end,.44+.17*k)
                        tip('白槐' if (k+it)%3 else '槐叶',twig,angle,R(-.607,1.184),R(.699,1.23),R(.79,.994),R(-1.38,1.5),.116)
                    if it%3==2:
                        p0=mixv(start,end,.74)
                        p1=add(p0,mul(axis(az+R(-1.2,1.27),R(-1.14,-.35)),R(.28,.47)))
                        tube('树梢',p0,p1,.00372,.00172,4)
                        points.append((p1,az,it==8 and j in (8,11,13)))
        stock.append((key,points))
    trees=[s for s in locations if s[0] in ['刺槐0','刺槐1','刺槐2'] and Y(493)<s[2]<Y(657)]
    for j,s in enumerate(trees):
        px,py,pz=forks[s[0]];theta=s[4]
        x=s[1]+(px*cos(theta)-py*sin(theta))*s[5]
        y=s[2]+(px*sin(theta)+py*cos(theta))*s[6]
        z=s[3]+pz*s[7];rot=R(-.546,.542)+(pi if x>X(640) else 0)
        key,items=stock[(j+1)%4]
        factor=R(.842,1.178) if j!=4 else 1.061
        height=R(.719,1.063)
        place(key,x,y,z,rot,(factor,factor,height),R(.932,1.))
        with at(x,y,z,rot):
            for p,angle,hero in items:
                if p[2]*height+z<2.321 or (not hero and R(0,1)<.197):continue
                key2='刺槐 · 垂序' if hero else '槐荫 · 浅色花束'
                place(key2+str(rng.randrange(3)),p[0]*factor,p[1]*factor,p[2]*height,
                      angle+R(-1.441,1.187),R(.848,1.224))



def residence_beds():
    # A low clipped hedge under the windows, interrupted at each entrance.
    import residences
    rng.seed(102732)
    for n,v,left,right in [(11,330.79,450.41,525.11),(13,331.17,335.06,431.93),
                           (12,268.23,358.04,454.86),(14,268.61,265.33,340.43)]:
        with assembly(str(n)):
            u=residences.entry_uv(n)[0]
            for a,b in [(left,u-6.78),(u+6.78,right)]:
                hedge(a,v,b,v,.918,.736)
                for t in seql(a+.84,b-.89,round((b-a)/3.12)):
                    shrub(t,v+R(1.143,1.726),R(.448,.667),R(.281,.578),R(0,1)>.911)
                for s in (a,b):
                    shrub(s,v+.151,.766,.894)
    with assembly('15'):
        _,entry=residences.entry_uv(15)
        for a,b in [(239.4,entry-6.55),(entry+6.55,325.41)]:
            hedge(237.71,a,237.71,b,.89,.724)
    for a,b in [(254.7,262.87),(459.26,478.65),(491.98,520.6)]:
        for u in seql(a,b,round((b-a)/1.77)):
            shrub(u,274.1,R(.41,.88),R(.47,.738))
    # Keep an open line through the two alleys between the long dormitories.
    for u,v,kind,s in [(421.6,184.46,'乔木',.882),(432.5,185.07,'行道树',.716),
              (447.73,186.43,'毛白杨',.798),(456.28,187.25,'行道树',.731),
              (526.9,205.9,'海棠',.783),(527,232,'行道树',.908),
              (527.61,243.32,'行道树',.944),(527.81,254.36,'海棠',1.),
              (527.42,264.98,'行道树',.917),(257.38,163.91,'行道树',.821),
              (246.21,189.56,'乔木',.892),(242.42,197.46,'乔木',.961),
              (247.25,206.46,'乔木',.904),(225.4,220.43,'海棠',.944),
              (207.29,221.52,'毛白杨',.821),(216.09,222,'毛白杨',.913)]:
        tree(u,v,kind,s,protect=True)
    hedge(525.46,201.79,525.49,217.81,.873,1.116)
    hedge(525.91,234.86,525.91,264.54,.817,1.318)

def library_beds():
    # Layers of clipped evergreen and tall, ivory flower spikes beneath
    # the white reading arcade. Leave both the paved path and ring free.
    old=rng.getstate();rng.seed(40718)
    with assembly('04'):
        hedge(691.46,407.84,719.29,407.84,.868,1.21)
        for x1,y1,x2,y2 in [(694.97,441.58,698.5,432.77),(698.5,432.77,704.19,422.54),
                             (704.19,422.54,712.41,414.29),(714.21,413.19,720.82,410.12)]:
            hedge(x1,y1,x2,y2,.746,1.24)
        for x,y,s in [(692.86,440.23,1.057),(691.84,413.29,.97),(699.81,428.72,1.199),
                      (742.31,410.04,.923),(738.27,411.47,.754),(696.73,419.18,1.117)]:
            shrub(x,y,s,s*1.133,False)
    with assembly('N3'):
        for x,y,s in [(702.35,449.78,1.209),(699.86,449.78,1.031),(697.48,454.88,1.122),
                      (701.48,454.86,1.257),(693.74,457.16,1.183),(706.39,451.26,.939),
                      (708.32,455.47,.878),(712.18,466.47,1.148),(716.48,466.17,.858),
                      (715.19,464.14,.997),(727.68,465.99,.939),(728.93,465.51,.783)]:
            place('剑叶兰',*P(x,y,.119),R(0,pi),s)
        for x1,y1,x2,y2 in [(690.82,458.46,702.95,458.46),(702.94,458.47,707.31,456.91)]:
            hedge(x1,y1,x2,y2,.698,1.153)
    rng.setstate(old)

def clipped_hedge(j):
    """Rounded base, clipped shoulders, young branches over the seams."""
    rr=random.Random(3302+j*109);rnd=rr.uniform
    # Build only a short unit. It is shared by every long run on campus.
    section=[(-.274,.022,.436),(-.356,.121,.59),(-.394,.284,.73),(-.399,.566,.85),
             (-.37,.689,.932),(-.302,.746,.979),(-.104,.773,.977),
             (.14,.776,.971),(.298,.738,.964),(.365,.702,.924),
             (.394,.56,.858),(.407,.312,.73),(.352,.126,.567),(.259,.022,.46)]
    chord=[.0]
    for p,q in zip(section,section[1:]):chord.append(chord[-1]+dist(p[:2],q[:2]))
    prev=None
    for x in [-.557,-.485,-.283,-.069,.115,.28,.49,.557]:
        sx=1.-max(0,abs(x)-.474)*.876
        band=[]
        for i,(y,z,l) in enumerate(section):
            yy=y*sx+rnd(-.013,.013);zz=z*sx+rnd(-.014,.014)
            band.append(((x,yy,zz),(x/1.124,chord[i]/1.071+j*.371),min(1.,l*rnd(.923,1.067))))
        for i in range(len(section)):
            v=(i+1)%len(section)
            if prev:
                ps=[prev[i],band[i],band[v],prev[v]]
                p,uv,cols=map(list,zip(*ps))
                face('篱',p,uv,cols=cols)
            if abs(x)>.55:
                p=[band[i][0],band[v][0],(x,0,.401)]
                if x>0:p.reverse()
                face('篱',p,[(pt[1]/1.21,pt[2]/1.119) for pt in p],cols=[.38+.628*pt[2] for pt in p])
        prev=band
    # Short fresh shoots, tied to shoulder and toe rather than a flat sheet.
    for side in (-1,1):
        for i in range(23):
            z=rnd(.1,.67)
            a=side*pi*.5+rnd(-1.07,1.07)
            l=rnd(.181,.302)
            p=(rnd(-.564,.564),side*(.351 if z<.21 else .393),z)
            v=add(p,mul(axis(a,rnd(.058,1.147)),l*.721))
            card('黄杨',p,v,axis(a+1.571,rnd(-.855,.865)),l*1.121,min(1.,.593+z*.574),i%2==0)
        for i in range(13):
            p=(side*rnd(.435,.545),rnd(-.306,.306),rnd(.074,.633))
            q=add(p,(side*rnd(.049,.147),rnd(-.101,.101),rnd(.064,.211)))
            card('黄杨',p,q,axis(pi*.5,rnd(-1.273,1.273)),rnd(.21,.298),.615+.507*p[2],i%2==0)
    for i in range(25):
        a=rnd(0,tau)
        p=(rnd(-.563,.563),rnd(-.33,.33),rnd(.703,.752))
        q=add(p,mul(axis(a,rnd(.101,.718)),rnd(.148,.238)))
        card('黄杨',p,q,axis(a+1.571,rnd(-.529,.579)),rnd(.21,.322),rnd(.823,.984),i%2==0)

def sword_leaves():
    rnd=random.Random(7792).uniform
    for i in range(87):
        a=i*2.3999+rnd(-.108,.108)
        up=.17+1.262*(i/86)**.731+rnd(-.091,.087)
        l=rnd(.658,.993)*(1.08 if i<56 else 1.133)
        bend=rnd(.229,.639)*(1.-.79*i/86)
        w=rnd(.021,.039)
        base=mul(axis(a,0),rnd(.006,.087))
        flank=mul(axis(a+pi*.5,0),w)
        tint=(rnd(.212,.341),rnd(.355,.566),rnd(.141,.277))
        if i<13:tint=(.49,.406,.204) if i%3==0 else (.248,.345,.147)
        prev=None
        for f,width in [(0,.413),(.28,.96),(.61,1),(.838,.663),(1,.017)]:
            p=add(base,mul(axis(a,up+(1-f)*.218),l*f))
            p=(p[0],p[1],max(.022,p[2]+.031-bend*.379*f**3))
            ridge=add(p,mul(axis(a,up+pi/2),width*.019))
            ring=[add(p,mul(flank,-width)),ridge,add(p,mul(flank,width))]
            if prev:
                for j in range(2):
                    t=mul(tint,(.749+.241*f)*(.788 if j else 1.))
                    face('磁白',[prev[j],prev[j+1],ring[j+1],ring[j]],t=t)
            prev=ring
    col('苞萼',0,0,.018,.104,.15,10,.863,r2=.058)

def ivory_bell(start,end,r,a,open_tip):
    axis_z=unit(sub(end,start))
    side=unit(cross(axis_z,(1.,0,0)))
    axis_y=unit(cross(axis_z,side))
    tip_pos=mixv(start,end,.927)
    tube('苞萼',start,mixv(start,end,.143),.007,.014,5)
    tube('磁白',mixv(start,end,.244),tip_pos,.004,.005,5,(.947,.749,.361))
    def pt(t,d,b):
        return add(mixv(start,end,t),mul(add(mul(side,cos(b)),mul(axis_y,sin(b))),r*d))
    for j in range(6):
        deep=j%2
        b=a+j*tau/6
        col=(.986,.912,.721) if deep else (1.,.986,.894)
        s=.866 if deep else 1.
        last=None
        for t,rad,angle,k in [(.072,.29,.51,.768),(.413,.906,.682,.876),
                              (.756,1.03,.631,.977),(.947,.829 if open_tip else .544,.462,.965)]:
            coords=[pt(t,s*rad,b-angle),pt(t+.043,s*rad+.092,b),pt(t,s*rad,b+angle)]
            if last:
                for m in (0,1):face('磁白',[last[m],last[m+1],coords[m+1],coords[m]],t=mul(col,k))
            last=coords
        face('磁白',[last[0],last[1],pt(1.058+.018*sin(b),.661 if open_tip else .398,b)],t=col)
        face('磁白',[last[1],last[2],pt(1.058+.018*sin(b),.661 if open_tip else .398,b)],t=col)

def a_court_beds():
    old=rng.getstate();rng.seed(75519)
    with assembly('01'):
        for x in (802.69,820.72):
            hedge(x,498.92,x,538.56,.795,1.104)
            hedge(x,550.69,x,554.02,.77,.94)
        for u in (804.16,820.22):
            shrub(u,550.66,.949,1.042)
            shrub(u,553.46,1.259,1.444)
    with assembly('N10'):
        for x,y,w,h in [(782.46,547.7,1.107,1.076),(783.56,539.79,1.117,1.124),
                      (786.42,536.62,1.323,1.219),(786.53,546.84,1.336,1.349),
                      (794.03,544.53,1.44,1.627),(798.68,539.51,1.137,1.186),
                      (798.8,547.86,1.399,1.527),(772.25,550.67,1.18,1.063),
                      (768.93,549.73,1.047,1.292),(757.31,550.83,1.023,.937),
                      (766.64,538.94,1.831,1.62),(755.31,539.34,1.089,.931)]:
            shrub(x,y,w,h,False)
        for j in range(44):
            x=R(753.85,780.75)
            y=R(534.71,538.98) if j%2 else R(549.93,553.79)
            if not beside((x,y),.29):shrub(x,y,R(.448,.881),R(.339,.684))
        for u,v,kind,sc in [(789.62,547.29,'乔木',1.18),(783.78,536.1,'海棠',.997),
                           (762.23,551.72,'海棠',1.026),(754,537.34,'乔木',.897)]:
            tree(u,v,kind,sc,.072,3.,True)
    rng.setstate(old)


def willow_garden():
    # Shaded pockets frame the two ends of the long water view, leaving
    # the western bank, arch landings and the school-side entrance open.
    rng.seed(688127)
    for j in range(3):leafy_tree('疏柳'+str(j),'柳梢',8.936+.517*j,3.13+j*.218,.207)
    rng.seed(688129)
    for i,(x,y,s,rot) in enumerate([(725.53,681.73,.858,-.149),(743.87,680.95,.736,-2.973),
            (754.66,681.59,.959,-1.149),(774.32,681.36,.982,.992),(785.58,683.13,.878,-.129),
            (794.69,682.91,.869,2.297),(789.96,702.87,.885,1.644),(770.86,703.46,.856,-2.967),
            (732.51,707.84,.824,-2.796),(721.49,684.17,.803,2.739)]):
        willow='岸柳'+str(i%2) if i in (0,3,8) else '疏柳'+str(i%3)
        place(willow,*P(x,y,.09),rot,(s,s,s*R(.996,1.142)),(R(.876,.958),R(.898,.97),R(.763,.856)))
        if i==6:
            # Anchor the overhanging twigs to the actual, slightly bent trunk.
            px,py,pz=forks[willow]
            z=geom.locations[-1][7]
            pivot=add(P(x,y,.09),((px*cos(rot)-py*sin(rot))*s,(px*sin(rot)+py*cos(rot))*s,pz*z))
            banks.fringe(pivot)
        solid(X(x),Y(y),.421*s,.417*s,'trunk')
        planted.append((x,y,'垂柳'))
    for i,(u,v,w) in enumerate([(725.3,688.35,1.06),(727.9,684.48,.917),(731.83,684.01,.606),
        (739.71,684.19,.81),(740.74,685.32,.779),(745.15,682.67,.744),(753.81,683.64,.751),
        (756.19,682.18,.833),(768.73,681.52,.89),(774.1,681.48,.537),(783.17,682.28,.947),
        (786.85,683.52,.77),(792.98,687.74,.979),(793.6,691.24,.849),(791.91,699.34,1.107),
        (787.56,701.74,1.213),(784.28,702.16,.747),(770.43,702.63,.919),(764.04,703.4,.873),
        (754.79,702.23,.827),(742.31,703.46,.757),(734.94,705.76,.917),(732.17,705.56,.569),
        (728.86,704.82,.843),(725.29,701.03,.875),(723.86,698.51,.759)]):
        for j in range(9):
            x=u+R(-1.72,1.54)*w;y=v+R(-.91,.927)
            if abs(x-747.8)<3.45 or abs(x-759.52)<2.49:continue
            if beside((x,y),.19):continue
            place('水岸 · 莎草'+str(j%3),*P(x,y,.137),R(-pi,pi),w*R(.671,1.633))
            if j<2 and i%3==0:shrub(x,y,.721*w,.561*w)
    for u,v,s in [(726.51,683.36,.872),(742.47,681.67,.688),(785.64,681.97,1.02),(793.44,700.9,.903),
                  (793.77,698.55,.738),(794.18,687.46,.773),(733.02,706.35,.761),(716.2,703.43,.864)]:
        place('剑叶兰',*P(u,v,.126),R(-pi,pi),s)



def approach_trees():
    # In the aerial view there are two layers of canopy behind the pink
    # flowering trees. Keep sightlines to the library and the gate at ground level.
    rng.seed(6151)
    for x,y,kind,sc in (
        (870.6,684.32,'乔木',1.332),(858.2,682.65,'乔木',1.191),(846.5,682.86,'毛白杨',1.126),
        (828.5,682.12,'乔木',1.316),(820.4,684.1,'乔木',1.067),(797.44,682.41,'乔木',1.018),
        (870.71,652.3,'乔木',1.237),(851.59,651.01,'乔木',1.371),(830.28,651.7,'乔木',1.307),
        (822.52,652.1,'毛白杨',1.154),(798.19,650.53,'乔木',1.279),(769.43,650.3,'乔木',1.157),
        (707.49,652.36,'乔木',1.168),(685.71,651.33,'乔木',1.064),(665.63,651.04,'乔木',1.099),
        (873.19,465.12,'毛白杨',1.036),(857.39,471.74,'乔木',1.326),(831.89,466.12,'乔木',1.37),
        (790.84,463.46,'乔木',1.185),(776.32,463.14,'乔木',1.03),(686.9,463.49,'毛白杨',1.12),
        (667.32,468.64,'乔木',1.046),(665.3,453.6,'乔木',1.162),(662.59,502.91,'乔木',1.195),
        (678.8,510.6,'乔木',1.166),(702.56,505.36,'毛白杨',1.068),(748.22,508.44,'乔木',1.079),
        (766.65,509.11,'乔木',1.171),(784.54,509.73,'毛白杨',1.101),(842.37,510.68,'乔木',1.194),
        (871.03,504.6,'乔木',1.274),(872.01,521.29,'毛白杨',.991),(858.53,536.61,'乔木',1.084),
        (868.78,553.03,'乔木',1.191),(797.63,552.48,'乔木',1.168),(754.57,548.61,'乔木',1.135),
        (758.19,524.86,'乔木',1.023),(762.9,619.64,'乔木',1.246),(755,643.6,'乔木',1.174),
        (692.74,641.12,'乔木',1.113),(793.17,624.52,'毛白杨',1.035),(863.62,635.76,'乔木',1.185)):
        tree(x,y,kind,sc,.064,5.38,True)
    for a,b,v in ((805.2,811.52,682.98),(863.32,873.,682.99),
                  (677.2,697.12,656.41),(697.72,710.07,656.38),
                  (858.14,874,478.79),(850.28,869.8,502.83)):
        # Avoid doubling the already planted sections of hedge.
        if v not in (502.83,478.79,656.41):hedge(a,v,b,v,.852,1.013)
        for t in seql(a,b,round((b-a)/2)+1):
            q=v+1.83 if v in (502.83,682.98,682.99) else v-1.944
            if not beside((t,q),.332):shrub(t,q,R(.584,.928),R(.642,.884))
