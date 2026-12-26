"""庭院。根据公开校园相册中的白桥、月洞窗、凉亭、圆廊和石柱造型搭建。"""
from finishes import *
from grounds import smooth,rounded,polygon,route
rr=random.Random(7534)
mat('丹柱','80352a','chalk.jpg',2.1,.53)
mat('黑木','402921','chalk.jpg',2.2,.48)
mat('青绿','275f57',rough=.60)
mat('檐脊','454749','chalk.jpg',.9,.69)
mat('檐瓦','373c3f','tiles.jpg',1.1,.54,norm=.49)
mat('水光','bdd3c3',rough=.20,kind='spray')
mat('碑文','345c4d')
mat('碑面','bc9875','granite.jpg',1.5)
mat('青铜像','474941','granite.jpg',1.83,.54,.48)
mat('地灯','3b4542')
import waterside, reading, veranda, colonnade, south_stones, shelter, south_pool, grotto, fountain
rock=waterside.rock

def stone_lattice(x,y,w,h,z,colour='石灰'):
    for u in [-1,1]:
        box(colour,x+u*(w/2-.032),y,z,.08,.104,h)
    for u in (z,z+h-.078):
        box(colour,x,y,u,w,.109,.086)
    for s in [-1,1]:
        tube(colour,(x-s*w/2,y,z+.03),(x+s*w/2,y,z+h-.03),.023,N=4)
def fret(x,y,w,h,z,colour='黑木'):
    for s in [-1,1]:
        pts=[(x+s*u*w,y,z+v*h) for u,v in [(0,.1),(.45,.1),(.45,.87),(.20,.87),(.20,.38),(.36,.38),(.36,.67),(.27,.67)]]
        chain(colour,pts,.028,4)
        chain(colour,[(x+s*u*w,y,z+v*h) for u,v in [(.09,.11),(.09,.92),(.19,.92)]],.027,4)
def hip_roof(r,n,z,h,rot=0):
    # Curved, splayed hips and rows of convex ceramic tiles
    for i in range(n):
        a,b=rot+i*tau/n,rot+(i+1)*tau/n
        def g(t,v,off=0):
            x=mix(cos(a),cos(b),v);y=mix(sin(a),sin(b),v)
            rad=r*t
            rise=h*(.14*(1-t)+.86*(1-t)**1.85)+h*.32*t**3.2*abs(2*v-1)**2.64
            return (x*rad,y*rad,z+rise+off)
        N=25;M=9
        for j in range(N):
            u0=j/N;u1=(j+1)/N
            for k in range(M):
                t0=.033+.967*k/M;t1=.033+.967*(k+1)/M
                face('檐瓦',[g(t0,u0),g(t0,u1),g(t1,u1),g(t1,u0)],uvrect(1/5,1/3,j/5,k/3),1-.05*(j%3))
            for m in range(5):
                tube('檐脊',g(.52+.096*m,u0,.021),g(.616+.096*m,u0,.021),.029,N=4)
            tube('檐脊',g(1,u0),g(1,u1),.086,N=7)
            tube('丹柱',g(1,u0,-.146),g(1,u1,-.146),.079,N=5)
        for j in range(17):tube('檐脊',g(.07+j*.93/17,0,.081),g(.07+(j+1)*.93/17,0,.081),.106,N=6)
        edge=g(1,0,.10);tip=add(edge,(cos(a)*.134,sin(a)*.134,.52))
        tube('檐脊',edge,tip,.133,.022,8)
        oval('檐脊',*tip,.039,.039,.065,1,7,4)
        # Brackets and ends of the small rafters under the eaves
        for j in range(14):
            t=(j+.5)/14
            tube('青绿',g(.37,t,-.16),g(.955,t,-.147),.043,N=4)
        for u in (.054,.946):
            tube('青绿',g(.54,u,-.68),g(.92,u,-.168),.084,N=4)
    col('檐脊',0,0,z+h-.14,.153,.32,12,r2=.085)
    oval('檐脊',0,0,z+h+.24,.159,.159,.198,1,14,7)
    col('檐脊',0,0,z+h+.39,.068,.16,10,r2=.02)
def pavilion(name,px,py,n=6,R=2.45,ang=0):
    with group(name,GREEN,*P(px,py),ang):
        for j in range(2):col('基石',0,0,.097+j*.125,R+.44-.16*j,.133,n)
        for i in range(n):
            a=i*tau/n;u=R*cos(a);v=R*sin(a)
            col('基石',u,v,.31,.26,.31,8)
            col('丹柱',u,v,.52,.146,2.965,14)
            for z in [3.05,3.27,3.49]:col('青绿',u,v,z,.239,.105,8)
            solid(u,v,.38,.38,'post')
            # Four bench bays and two open approaches through the small pavilion.
            with at(0,0,0,a+pi/n-pi/2):
                y=R*cos(pi/n)
                w=2*R*sin(pi/n)
                box('青绿',0,y,3.24,w,.197,.328,base=True)
                box('老金',0,y+.104,3.31,w-.38,.019,.021)
                box('老金',0,y+.104,3.5,w-.38,.019,.019)
                box('宝蓝',0,y,3.54,w+.07,.29,.164)
                for j in range(3):fret((j-1)*(w-.19)/3,y,(w-.19)/3,.391,2.87,'黑木')
                if i not in (1,1+n//2):
                    box('黑木',0,y-.083,.727,w,.43,.112,base=True)
                    for z in [.948,1.12,1.27]:box('黑木',0,y+.1,z,w,.063,.061)
                    for j in [-1,1]:box('黑木',.31*w*j,y-.07,.33,.095,.19,.392)
                    solid(0,y,w-.23,.419)
        step(0,0,(R+.21)*1.68,(R+.21)*1.68,.353)
        for i in range(n):
            with at(a=i*tau/n-pi/2):
                for y,w,z in ((R-.086,.422,3.277),(R+.064,.589,3.416),(R+.136,.747,3.544),(R+.204,.522,3.718)):
                    box('黑木',0,y,z,w,.397,.133,base=True)
                    for s in (-1,1):
                        box('水榭金箔',s*(w/2-.041),y+.205,z+.024,.041,.017,.065)
                    box('水榭金箔',0,y+.205,z+.025,.156,.019,.018)
                for j in (-1,1):
                    tube('丹柱',(0,R,2.919),(j*.51,R-.146,3.324),.072,.042,6)
        hip_roof(R+1.084,n,3.77,1.97)
def hall_roof(x,y,w,d,z,h):
    with at(x,y,z):
        for s in [-1,1]:
            for j in range(6):
                def knot(t,u):return (u*w/2,s*t*d/2,h*(1-t)**1.52+.155*abs(u)**9*t*t)
                for k in range(6):
                    a=2*k/6-1;b=a+2/6
                    face('檐瓦',[knot(j/6,a),knot(j/6,b),knot((j+1)/6,b),knot((j+1)/6,a)],uvrect(w/6.6,.29))
                for u in [-1,1]:
                    tube('檐脊',knot(j/6,u),knot((j+1)/6,u),.091,N=6)
            for x in seql(-w/2+.05,w/2-.05,round(w/.216)):
                tube('檐脊',(x,s*d*.33,h*.21),(x,s*d*.5,.014),.029,N=5)
            box('黑木',0,s*(d/2-.27),-.26,w,.144,.19,base=True)
            for u in [-1,1]:
                tube('檐脊',(u*w/2,s*d/2,.118),(u*(w/2+.12),s*(d/2+.14),.446),.092,.039,6)
        tube('檐脊',(-w*.5-.1,0,h),(w*.5+.1,0,h),.115,N=8)
def gallery(name,px,py,a,L,holes=True,corner=False):
    with group(name,GREEN,*P(px,py),a):
        d=2.75;bays=round(L/3.3);span=L/bays
        box('板岩',0,0,.019,L,d,.28)
        step(0,0,L,d,.30)
        for j in range(bays+1):
            x=(j-bays*.5)*span
            for s in [-1,1]:
                col('黑木',x,s*1.13,.298,.118,2.78,10)
                col('基石',x,s*1.13,.298,.156,.21,10)
                solid(x,s*1.13,.249,.25,'post')
            if j<bays:
                face('黑木',[(x,-1.22,3.013),(x+span,-1.22,3.013),(x+span,1.22,3.013),(x,1.22,3.013)])
                if holes and j%3!=1:
                    # White courtyard wall with a recessed geometric window
                    mid=x+span*.5
                    for s in [-1,1]:
                        box('灰泥',mid,-1.13,.306 if s<0 else 2.04,span,.195,.85 if s<0 else 1.01)
                        box('灰泥',mid+s*(span/4+.32),-1.13,1.114,(span-1.25)/2,.195,.94)
                    veranda.grille(mid,-1.13,1.596,.468)
                    for side in (-1,1):
                        box('灰泥',mid+side*.541,-1.13,1.142,.182,.195,.931)
                    box('灰砖墙脚',mid,-1.13,.313,span,.244,.321)
                    box('板岩',mid,-1.13,.601,span,.275,.049,.837)
                    solid(mid,-1.13,span,.191)
                if (j%3!=1 or not holes) and not (corner and j==bays-1):
                    mid=x+span*.5
                    for dz in [.97,1.12,1.26]:box('黑木',mid,1.146,dz,span,.073,.064)
                    box('廊椅木色',mid,.961,.675,span,.401,.104,base=True)
                    for j0 in [-.129,0,.129]:
                        box('水榭乌木',mid,.957+j0,.778,span,.009,.002)
                    solid(mid,1.02,span,.427)
                for k in range(9):
                    box('廊椅木色',x+(k+.5)*span/9,0,2.96,.051,2.29,.097,.674,base=True)
                for sy in [-1,1]:
                    box('水榭乌木',x+span/2,sy*1.13,2.74,span,.231,.32,base=True)
                    box('水榭金箔',x+span/2,sy*1.026,2.737,span,.046,.019)
                    box('黑木',x+span/2,sy*1.05,2.458,span,.067,.039,base=True)
                    for i in range(5):
                        place('花窗 · 金漆缠枝',x+(i+.5)*span/5,sy*1.251,2.895,scale=(span/3.23,1.,1.25))
                    for p in [2.785,2.995]:
                        box('老金',x+span/2,sy*1.249,p,span,.015,.014)
                    for r in range(3):
                        fret(x+(r+.5)*span/3,sy*1.13,span/3-.042,.269,2.478,'黑木')
        if name=='北院 · 临水长廊':
            # Bank between the closed section of the wall and the edge of the water
            solid(-.459,1.494,2.018,.451,'pond')
        hall_roof(0,0,L+.61,d+.62,3.082,.88)


def white_bridge(px,py):
    # Stone abutments and a clear arch. The near stair stops short of
    # the circular inlay on the south plaza.
    with group('南院 · 白石拱桥',GREEN,*P(px,py),pi/2):
        w=2.638;h=1.57
        lip=1.103;run=.477;stop=lip+run*9
        def elev(x):return h-.136*max(0,abs(x)-lip)/run
        def foot(t):return 1.261-1.411*(t/4.684)**2
        for i in range(50):
            x=stop*(i/25-1);xx=x+stop/25
            for s in [-1,1]:
                y=s*w*.5
                face('石灰',[(x,y,foot(x)),(xx,y,foot(xx)),(xx,y,elev(xx)),(x,y,elev(x))],t=.998 if i%5 else .974)
                tube('檐口',(x,y+.009*s,foot(x)),(xx,y+.009*s,foot(xx)),.052,N=7)
                if i%3==0:
                    tube('阴缝',(x,y+s*.003,foot(x)),(x,y+s*.003,elev(x)-.014),.004,N=4,t=.883)
            face('石阶青砖',[(x,-w/2,foot(x)),(xx,-w/2,foot(xx)),(xx,w/2,foot(xx)),(x,w/2,foot(x))])
        for s in [-1,1]:
            for j in range(9):
                x=(lip+run*(j+.5))*s
                z=h-(j+1)*.136+.049
                box('基石',x,0,z-.197,run+.006,w-.047,.203,.911 if j%2 else .969,base=True)
                box('汉白玉',x+s*.212,0,z-.041,.052,w-.046,.044,.864)
                for k in range(3):
                    box('阴缝',x+s*(.111+.022*k),0,z+.009,.007,w-.408,.004,.857)
                step(x,0,run+.016,w-.07,z+.01)
            box('花岗踏步',s*(stop+.388),0,.114,.791,w,.148,.817)
            box('基石',s*(stop+.389),0,.232,.819,w+.027,.057,base=True)
            step(s*(stop+.388),0,.807,w,.291)
            # Extend the rail down in one carved, scroll-shaped cheek.
            for side in (-1,1):
                with at(s*stop,side*1.212,0,pi if s<0 else 0):
                    box('雕花',.337,0,.234,.751,.232,.224)
                    for j in range(6):
                        x=j*.113+.084
                        z=.35+.651*(1-x/.823)**.642
                        box('汉白玉',x,0,.312,.122,.194,z-.316)
                        tube('雕花',(x,.114,z-.084),(x,-.114,z-.084),.124,N=11,caps=True)
                    for d in (-1,1):
                        pts=[(.452+.184*t*cos(t*6.891),d*.124,.525+.172*t*sin(t*6.891)) for t in seql(.0,1,18)]
                        chain('雕花',pts,.023,6,.942)
                    solid(.396,0,.737,.228,'bridge')
        for j in range(4):
            box('基石',-lip+(j+.5)*lip*.5,0,h-.132,lip*.5-.003,w-.036,.194,.932 if j%2 else .973,base=True)
        step(0,0,2*lip+.012,w,1.634)
        for s in [-1,1]:
            y=s*1.212
            posts=[-stop,-(lip+run*4.5),-lip,lip,lip+run*4.5,stop]
            for x in posts:
                h0=elev(x)
                box('汉白玉',x,y,h0-.039,.237,.239,.914,.961,base=True)
                box('雕花',x,y,h0+.848,.279,.282,.081)
                box('汉白玉',x,y,h0+.929,.246,.253,.068)
                place('小桥 · 云纹望柱',x,y,h0+.978,scale=.891)
            for x1,x2 in zip(posts,posts[1:]):
                z1=elev(x1);z2=elev(x2)
                for h1,r in [(.022,.089),(.097,.071),(.432,.047),(.727,.062),(.796,.068)]:
                    tube('汉白玉',(x1,y,z1+h1),(x2,y,z2+h1),r,N=8)
                for m in range(4):
                    t=(m+.5)/4
                    xx=mix(x1,x2,t);z=mix(z1,z2,t)
                    col('汉白玉',xx,y,z+.426,.051,.31,8)
                    col('雕花',xx,y,z+.476,.072,.163,8,r2=.059)
                    col('汉白玉',xx,y,z+.591,.059,.059,8,r2=.071)
                for f in [.214,.5,.786]:
                    xx=mix(x1,x2,f);z=mix(z1,z2,f)
                    sl=(z2-z1)/(x2-x1)
                    for a in [-1,1]:
                        v=y+a*.052
                        verts=[(xx+k,v,z+.149+k*sl+dh) for k,dh in [(-.311,0),(.311,0),(.311,.28),(-.311,.28)]]
                        face('汉白玉',verts,t=.919)
                    place('小桥 · 栏板卷草',xx,y,z+.167,scale=(.796,1,.967))
            hitline((-stop,y),(stop,y),.186,'bridge')

def koi():
    # Rounded spindle bodies, caudal fins, paired pectorals and asymmetric
    # patches. All are underneath the water and can also be edited in Blender.
    dice=random.Random(8589)
    ivory=(1.,.922,.787)
    red=(.978,.382,.146)
    gold=(.996,.702,.174)
    burnt=(.773,.275,.097)
    shadow=(.21,.25,.238)
    fish=['锦鲤 · 红白','锦鲤 · 山吹','锦鲤 · 昭和','锦鲤 · 丹顶']
    for k,name in enumerate(fish):
        with group(name,GREEN,asset=True,detail='koi',shadow=False):
            # The long axis points along +X. Z is always below the pond surface.
            body=[(-.179,.008,.006,0.),(-.14,.015,.011,0.),(-.089,.028,.019,.002),
                  (-.023,.042,.024,.004),(.045,.042,.026,.005),(.096,.038,.024,.003),
                  (.133,.026,.018,.001),(.152,.011,.009,-.002),(.156,.002,.002,-.005)]
            rings=[]
            for x,b,h,z in body:
                rings.append([(x,b*cos(a),z+h*sin(a)) for a in seql(0,tau,11)])
            regions=[(a,dice.uniform(-.027,.027),dice.uniform(.021,.057)) for a in (-.127,-.077,.018,.079,.105)]
            for i in range(len(rings)-1):
                for j in range(10):
                    p=rings[i][j]
                    color=gold if k==1 else ivory
                    if k==3 and i in [5,6] and j in [1,2,3]:color=red
                    if k in (0,2):
                        for m,(a,b,rad) in enumerate(regions):
                            if hypot(p[0]-a,p[1]-b)<rad:color=red if k==0 or m%2==0 else shadow
                    if k==1 and (i%3==1 or j%3==1):color=(.92,.584,.166)
                    if i==0:color=ivory
                    t=.86+.14*dice.random()
                    face('锦鲤',[rings[i][j+1],rings[i][j],rings[i+1][j],rings[i+1][j+1]],t=tuple(c*t for c in color))
            for s in [-1,1]:
                tail=(1.,.834,.652) if k!=1 else gold
                p,q=(-.162,0,0),(-.218,.008,0)
                r=(-.249,.052*s,.002);u=(-.20,.031*s,.004)
                face('锦鲤',[p,q,r,u],t=tail)
                face('锦鲤',[p,u,(-.17,.01*s,-.004)],t=ivory)
                face('锦鲤',[(.005,.026*s,0.),(.049,.031*s,0.),(.013,.087*s,.006),(-.021,.062*s,.004)],t=tail)
                face('锦鲤',[(-.079,.018*s,.003),(-.044,.021*s,.003),(-.077,.053*s,.005)],t=tail)
                oval('锦鲤',.111,.028*s,.013,.0063,.004,.0045,(.103,.108,.109),5,3)
    randomizer=random.Random(28)
    for i in range(37):
        left=i%2==0
        u=randomizer.uniform(786.6,801.7) if left else randomizer.uniform(822,841)
        v=randomizer.uniform(426.,442.7)
        if 835<u<850 and v<428:v+=4.32
        if i>=26:
            u=793.9+randomizer.uniform(-4.4,4.32)
            v=442.5+randomizer.uniform(-2.19,1.98)
        l=randomizer.uniform(.64,1.183)
        place(fish[i%4 if i%7 else 0],*P(u,v,randomizer.uniform(.147,.151)),randomizer.random()*tau,(l,l,l*.871))
def lake():
    outline=[(778,421),(789,417),(798,418),(806,421),(811,421),(817,420.17),(823,419.23),
             (841,419.62),(854,421.17),(860,431),(857,444),(853,449),(849,450),(840,454),
             (837,460),(823,456),(816,449),(810,445.9),(805,446.0),(798,450),
             (788.66,452.76),(785.62,447.18),(784.6,444.51),(783.04,440.76),(782.52,435.43),(777.8,431.55)]
    outline=smooth([P(*p)[:2] for p in outline],2,True)
    with group('北院 · 园池与叠石',GREEN):
        edge=outline
        polygon(edge,'池床',.114,.69)
        polygon(edge,'水',.197)
        waterside.shore(edge)
        for j,p in enumerate(edge):
            q=edge[(j+1)%len(edge)]
            x,y=mixv(p,q,.5)
            if abs(x-X(810))<1.84:continue
            if x>X(841) and y>Y(448):continue
            if x>X(854) and Y(426)<y<Y(443):continue
            if x>X(774) and x<X(789) and y>Y(434.7):continue
            if X(787.6)<x<X(801.8) and y>Y(445):continue
            rock(x,y,.132,rr.uniform(.433,.967),rr.uniform(.351,.671),rr.uniform(.217,.535),rr.random()*tau,t=1.,n=8)
        # Follow the true shore with narrow cross-sections. Keep the two
        # bridge landings open and prevent map teleports into the water.
        x=min(p[0] for p in edge)+.09
        while x<max(p[0] for p in edge):
            ycross=sorted(a[1]+(x-a[0])*(b[1]-a[1])/(b[0]-a[0])
                for a,b in zip(edge,edge[1:]+edge[:1]) if min(a[0],b[0])<=x<max(a[0],b[0]))
            if abs(x-X(810))>1.426:
                for l,r in zip(ycross[::2],ycross[1::2]):
                    solid(x,(l+r)*.5,.272,r-l+.13,'pond')
            x+=.271
        with at(*P(794.3,451.75),-.501):
            # Rough slabs on a gravel base facing the koi.
            for i in range(7):
                x=(i-3)*.81
                box('板岩',x,0,.079,.804,1.87,.184,rr.uniform(.907,1.02),base=True)
                step(x,0,.814,1.87,.263)
                box('卵石',x,-1.13,.097,.834,.585,.106,.86)
                for k in range(2):
                    place('卵石滩 '+str((i+k)%3),x,-1.01-k*.224,.199,scale=.894)
        koi()
        waterside.boulders()
    import lotus
    lotus.bank(edge)
    waterside.low_bridge()
    gallery('北院 · 临水长廊',847.18,415.54,0,19.406,corner=True)
    veranda.build(hall_roof,gallery)
    pavilion('北院 · 飞檐亭',857.48,455.96,6,2.426,0)
    grotto.build()
    south_pool.build(white_bridge)
    gallery('南院 · 小径旁的廊子',849,615.76,0,17.86,False)

LIBRARY_POOL=(726.9,445.8)
mat('池沿紫砂','994839','granite.jpg',1.14,.454,.12)
mat('池沿压边','b76c4f','granite.jpg',1.87,.399,.14)
def library_fountain():
    with group('图书馆前 · 红石圆池',GREEN,*P(*LIBRARY_POOL)):
        radius=7.574
        col('基石',0,0,.129,radius+.357,.091,106)
        col('门石座',0,0,.213,radius+.247,.241,108,caps=False)
        col('池沿紫砂',0,0,.217,radius+.252,.259,108,caps=False)
        col('池沿压边',0,0,.472,radius+.283,.039,108,caps=False)
        ring('池沿紫砂',0,0,radius,.565,.511,n=108)
        lip=circle(0,0,radius-.282,n=108)
        for a,b in zip(lip,lip[1:]+lip[:1]):
            wall('池沿紫砂',*a[:2],*b[:2],.272,.239,.855)
        ring('池沿压边',0,0,radius-.258,.038,.513,n=108)
        ring('池沿压边',0,0,radius+.253,.05,.513,n=108)
        disk('池床',0,0,radius-.24,.281,.65,n=108)
        disk('圆池水',0,0,radius-.256,.396,n=108)
        # Thin concentric strips fill the footprint for safe click-to-walk destinations.
        for i in range(-18,19):
            y=i*.405
            w=2*sqrt(max(.012,(radius-.036)**2-y*y))
            solid(0,y,w,.412,'pond')
        for i in range(72):
            a=i*tau/72
            line('门石座',((radius-.276)*cos(a),(radius-.276)*sin(a)),((radius+.278)*cos(a),(radius+.278)*sin(a)),.012,.515)
            if i%2==0:
                hitline((radius*cos(a),radius*sin(a)),(radius*cos(a+tau/36),radius*sin(a+tau/36)),.565,'pond')
        # Shallow rings of brass jets visible between the surface and the coping.
        for count,r,h in [(72,6.734,.121),(48,5.342,.101),(32,3.352,.135)]:
            for i in range(count):
                with at(a=tau*i/count):
                    col('铜',r,0,.355,.028,h,8,r2=.021)
                    col('铜字旧痕',r,0,.341+h,.031,.037,8)
                    col('暗框',r,0,.375+h,.016,.009,7)
                    if i%4==0:ring('倒影',r,0,.101,.007,.400,.325,3.794,8)
                    if i%6==0 and count==72:
                        col('地灯',r+.371,0,.32,.104,.10,10)
                        disk('路灯',r+.371,0,.079,.423,.799,n=12)
        # Ripples break up the reflection of the stone base.
        ring('倒影',0,0,1.539,.019,.403,n=63)
        ripple=random.Random(6721)
        for j in range(23):
            a=ripple.random()*tau
            ring('倒影',0,0,1.625+.089*(j%9),.009,.405,a,a+.912,16)
        for i in range(4):
            with at(a=tau*(i+.5)/4):
                col('基石',0,8.083,.137,.177,.285,20,.917,r2=.146)
                col('路灯',0,8.083,.416,.146,.064,20,.907)
                col('铝',0,8.083,.478,.152,.023,20)
                solid(0,8.083,.298,.298,'post')
        ring('径路',0,0,8.586,1.47,.147,n=108)
        ring('路边',0,0,9.32,.109,.163,n=108)
        for radius in (9.374,9.266):
            contour=arcpoints(0,0,radius,n=108)
            for a,b in zip(contour,contour[1:]):
                wall('路边',*a[:2],*b[:2],.086,.077,.894)
        for i in range(72):
            a=i*tau/72
            line('路边',(7.917*cos(a),7.917*sin(a)),(9.304*cos(a),9.304*sin(a)),.01,.149,.724)
    fountain.sculpture(*LIBRARY_POOL)
    with group('图书馆西侧 · 景石与花坛',GREEN):
        for x,y,r,h in [(698.2,453.86,1.523,.846),(702.31,452.91,.82,.694),(696,423,1.14,1.053),(745,414,.587,.618)]:
            if x==698.2:
                with at(*P(x,y),.063):
                    for u,v,z,w,d,q,a in [(-.73,.06,.13,.994,.657,.91,.318),(-.297,.014,.751,.712,.559,.735,.139),
                                              (-.273,.071,1.31,.677,.476,.519,.049),(.412,-.124,.623,.694,.603,.882,-.279),
                                              (.633,-.187,1.339,.912,.631,.557,-.414),(.918,-.208,1.688,.61,.598,.524,.02),
                                              (1.431,.106,.122,.64,.77,1.421,-.48),(-1.39,-.048,.135,.497,.688,.539,-.21)]:
                        south_pool.slab(u,v,z,w,d,q,a,'叠石青灰' if u>1 else '叠石暖灰',.959,10,2)
                    for pt in [(1.022,.186,1.922,.917),(-.474,.173,1.688,.724),(-1.16,.282,.811,.632)]:
                        south_pool.greenery(*pt)
            rock(*P(x,y,.122),r,r*.729,h,rr.random()*3)
            solid(X(x),Y(y),r*1.38,r,'rock')
    reading.arbour()


def garden():
    waterside.craft()
    library_fountain()
    lake()
    shelter.double_pavilion(hall_roof)
    south_stones.pillars()
    south_stones.pierced()
    south_stones.other_stones()
    colonnade.plaza()
    colonnade.rear_portico()
