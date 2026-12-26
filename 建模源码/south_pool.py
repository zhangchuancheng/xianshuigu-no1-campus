"""南院水景。池岸和拱桥、瀑布、红柱小亭分别由 S6、S7、S3 调整。"""
from finishes import *
from grounds import smooth,route
from layout import FEATURES
from waterside import flat_span,rock,marker
import shelter, cascade

rng=random.Random(670127)
rand=rng.uniform
mat('水边铭石','ead4bb','granite.jpg',1.131,.743,norm=.173)
mat('睡莲叶','548143','grass_path_2.jpg',1.8,.48)
mat('莲叶脉','7d985d',rough=.621)
mat('池石藻色','818b61','rock_boulder_dry.jpg',1.77,.746,norm=.427)
mat('水边栈木','826449','chalk.jpg',2.14,.724)
mat('叠石青灰','e4eff4','rock_boulder_dry.jpg',1.773,.68,norm=.58)
mat('叠石暖灰','fffdf4','rock_boulder_dry.jpg',1.981,.776,norm=.514)
mat('崖壁挂水','677467','rock_face_03.jpg',1.258,.283,norm=.396)
mat('崖壁石隙','9ea78f','rock_boulder_dry.jpg',1.613,.836,norm=.472)

# Both outlines run from the west bank towards the B wing. The narrowing
# at the arch is intentional. The island carries a second, low beam bridge.
WEST=(724.85,694.56)
EAST=(793.28,693.28)
TOP=[WEST,(725.27,690),(728.77,685.14),(735.43,684.4),(740.3,686.89),
     (744.36,685.18),(747.8,684.1),(753.46,684.68),(759.15,681.73),
     (769.36,682.35),(778.66,681.57),(785.56,684.39),(791.9,686.07),EAST]
BOTTOM=[WEST,(726.38,700.6),(730.04,704.76),(738.47,704.61),(744.1,700.41),
        (748.54,701.54),(753.22,701.01),(759.47,702.99),(767.02,702.63),
        (772.75,701.41),(780.03,701.49),(786.21,702.22),(791.6,699.37),EAST]
BRIDGE=FEATURES['S6'][1:3]
FLAT=759.52
FALL=FEATURES['S7'][1:3]

def sample(coast,u):
    for p,q in zip(coast,coast[1:]):
        if p[0]<=u<=q[0]:return mix(p[1],q[1],(u-p[0])/(q[0]-p[0]))
    return coast[-1][1]

def shoreline():
    north,south=[smooth(pts,2) for pts in (TOP,BOTTOM)]
    # Use the same cross-sections for both mesh and collision surfaces.
    old=None
    n=154
    for j in range(n+1):
        u=mix(WEST[0],EAST[0],j/n)
        p,q=sample(north,u),sample(south,u)
        if old:
            x,y,z=old
            x0=X(x);x1=X(u);dx=x1-x0
            for k,h,t in [('池床',.114,.794),('南池水',.197,1.)]:
                scale=mats[k]['tile']
                pts=[(x0,Y(y),h),(x0,Y(z),h),(x1,Y(q),h),(x1,Y(p),h)]
                if j==1:del pts[0]
                if j==n:del pts[3]
                face(k,pts,[(a/scale,-b/scale) for a,b,_ in pts],t)
            if abs((x+u)*.5-BRIDGE[0])>3.047 and abs((x+u)*.5-FLAT)>2.38:
                a=Y(min(y,p));b=Y(max(q,z))
                solid((x0+x1)*.5,(a+b)*.5,dx+.014,b-a+.075,'pond')
        old=(u,p,q)
    # A sloping apron of light gravel with broken, dark stone margins.
    rim=north+south[-2:0:-1]
    for i,(p,q) in enumerate(zip(rim,rim[1:]+rim[:1])):
        u,v=mixv(p,q,.5)
        if abs(u-BRIDGE[0])<3.439 or abs(u-FLAT)<2.32:continue
        a=atan2(q[1]-p[1],q[0]-p[0])
        l=dist(p,q)*S
        with at(*P(u,v),a):
            box('卵石',0,.019,.094,l+.158,1.181,.114,rand(.84,1.11))
            if l<.168:continue
            n=max(1,round(l/.95))
            for j in range(n):
                x=l*((j+.5)/n-.5)
                place('卵石滩 '+str((i+j)%3),x,.228,.206,rand(-.12,.114),(l/n*1.37,1.42,1.))
                if rand(0,1)<.486:
                    rock(x,-.531,.095,rand(.378,.783),rand(.318,.573),rand(.135,.425),rand(-.54,.38),
                         '湿石' if i%5 else '层石',rand(.917,1.257),9)
                if rand(0,1)<.227:
                    rock(x,.416,.108,rand(.27,.473),rand(.149,.37),rand(.11,.239),rand(-.398,.575),'池石藻色',1.01,8)
    for u,v,a,sz in [(728.1,686.67,-.218,1.02),(727.33,702.4,.373,.91),(741.23,702.64,-.553,.713),
                     (742.4,685.86,.453,.95),(753.86,683.79,-.176,.736),(772.61,682.62,.335,.823),
                     (789.34,685.75,.594,1.052),(792.39,697.96,-.447,.746),(785.74,702.12,.257,.784),
                     (772.46,701.64,-.584,.756),(752.5,702.7,-.375,.638),(737.71,704.23,.487,.552)]:
        with at(*P(u,v),a):
            rock(0,0,.149,sz,sz*.596,sz*.674,.081,'层石',1.114,10)
            rock(-.575*sz,.236*sz,.147,sz*.59,sz*.382,sz*.476,-.324,'湿石',1.218,9)
            solid(0,0,sz*1.682,sz*.967,'rock')

def lily(x,y,r,a,h,t):
    # A slit blade with a rolled edge and a vein fan, as seen by the falls.
    with at(x,y,h,a):
        def rim(az,f):
            return (r*f*cos(az),r*f*.923*sin(az),r*(.127+.062*sin(az*4.)+.044*sin(az*7.3))*f**2)
        for j in range(16):
            a=.114+j*(tau-.228)/16;b=a+(tau-.228)/16
            face('睡莲叶',[(0,0,-.004),rim(b,1.),rim(a,1.)],t=t*(.97+.066*sin(1.3*j)))
            if j%3==1:
                face('莲叶脉',[(0,0,-.002),add(rim(a,1.),(0,0,.001)),add(rim(a,.722),(0,.003,.003))],t=t*.93)

def shoals():
    for u,v,n in [(780.76,699.03,16),(788.41,690.32,11),(772.85,698.71,17),(754.42,689.24,8),
                  (730.84,698.92,9),(732.35,688.51,7),(786.38,698.41,12)]:
        with at(*P(u,v)):
            for j in range(n):
                a=2.4*j;d=sqrt(j)*.328
                lily(cos(a)*d,sin(a)*d*.657,rand(.099,.262),rand(0,tau),rand(.201,.214),rand(.79,1.19))
    names=['锦鲤 · 红白','锦鲤 · 山吹','锦鲤 · 昭和','锦鲤 · 丹顶']
    for u,v,k in [(733.88,696.14,5),(780.42,691.45,6),(740.08,691.11,8),(754.22,697.39,3)]:
        for j in range(k):
            size=rand(.711,1.139)
            place(names[j%4],*P(u+rand(-2.447,3.01),v+rand(-2.3,2.061),.148),rand(0,tau),(size,size,size*.812))

def crossing():
    flat_span(FLAT,699.99,4.422,2.003,.451,3)
    # Low wooden walk from the base of the rocks towards the main lane.
    for j in range(37):
        v=695.312-(j+.5)*.461
        with at(*P(FLAT,v)):
            h=.451 if j<28 else mix(.451,.115,(j-27)/9)
            box('水边栈木',0,0,h-.136,2.175,.214,.136,rand(.758,1.055),base=True)
            for s in (-1,1):
                if j<33:box('黑木',s*.972,0,h-.241,.138,.223,.125)
                for dy in (-.058,.055):col('铜',s*.945,dy,h-.002,.009,.006,6)
                if j%6==1 and j<29:
                    col('板岩',s*.871,0,.078,.121,h-.131,10)
                    box('亭柱栗漆',s*.969,0,h-.156,.111,.128,.895,base=True)
                    box('水边栈木',s*.969,0,h+.744,.152,.152,.027)
                if 1<=j<=25:
                    for z in (.331,.648):box('髹漆木座',s*.969,0,h+z,.079,.223,.078)
            step(0,0,2.173,.229,h+.003)
    for s in (-1,1):
        solid(X(FLAT)+s*.973,Y(689.16),.165,5.79,'bridge')
    route([(FLAT,704.9),(FLAT,706.44),(761.91,712.43)],1.935,'径路',.169,curve=1,edge=None)
    route([(BRIDGE[0],705.98),(BRIDGE[0],712.08),(750.13,716.88)],2.704,'径路',.165,curve=1,edge=None)
    route([(BRIDGE[0],675.95),(BRIDGE[0],678.6),(BRIDGE[0],681.92)],2.624,'径路',.168,curve=1,edge=None)
    # Embedded stepping stones below the willows.
    for a,b in [((717.81,698.45),(723.19,684.53)),((726.81,708.17),(734.92,706.92)),
                ((793.48,700.09),(796.39,687.18)),((778.14,705.61),(769.06,704.54))]:
        n=round(dist(a,b)/1.352)
        for j in range(n):
            u,v=mixv(a,b,(j+.5)/n)
            with at(*P(u,v),atan2(b[1]-a[1],b[0]-a[0])+rand(-.048,.037)):
                box('基石',0,0,.093,.511,.914,.079,rand(.891,1.064))
                step(0,0,.548,.967,.172)

def plaque():
    # A dark triangular inset is visible on the low boulder. The inscription
    # in the reference cannot be read reliably, so only the mount is modeled.
    with at(*P(737.88,708.14),-.558):
        solid(0,0,2.068,1.394,'rock')
        n=48
        edges=[]
        for i in range(21):
            lat=-.272+(pi/2+.271)*i/20.
            pts=[]
            for j in range(n):
                a=j*tau/n
                x=1.209*cos(a)*cos(lat)+.164*sin(lat)+.019*sin(a*3)*cos(lat)
                y=min(.492-.369*sin(lat),.874*sin(a)*cos(lat))
                z=.248+.883*sin(lat)+.045*sin(3*a)*cos(lat)-x*.063-.078*max(x,0.)**2
                pts.append((x,y,z))
            edges.append(pts)
        for j in range(n):
            q=(j+1)%n
            for a,b in zip(edges,edges[1:]):
                face('水边铭石',[a[q],a[j],b[j],b[q]],t=.972+.031*sin(q*.79))
        def p(x,z):return (x,.556-.399*(z-.244+.064*x),z)
        face('铭牌阴影',[p(-.718,.296),p(-.693,.756),p(.768,.641)])
        for x,z in [(-.636,.378),(-.642,.695),(.506,.622)]:
            oval('老金',*add(p(x,z),(0,.011,0)),.017,.017,.017,.842,7,4)
        oval('水边铭石',1.92,-.248,.193,.417,.481,.36,.957,19,9)
        solid(1.92,-.248,.757,.834,'rock')

def square_pavilion():
    x,y=FEATURES['S3'][1:3]
    with assembly('S3'),group('南院 · 读书亭',GREEN,*P(x,y)):
        for j in range(2):
            w=4.263-j*.285
            box('石阶青砖' if j==0 else '基石',0,0,.094+j*.13,w,w,.132,.919,base=True)
            step(0,0,w,w,.229+j*.13)
        r=1.653
        for i in range(4):
            with at(a=i*pi/2):
                col('石阶青砖',r,r,.348,.219,.227,10)
                col('池畔朱柱',r,r,.529,.136,2.956,20,r2=.124)
                for z,R,h,k in [(.519,.183,.055,'铜'),(.584,.137,.059,'檐下绛红'),
                                (3.136,.157,.118,'髹漆木座'),(3.359,.217,.279,'檐下墨绿')]:
                    col(k,r,r,z,R,h,12)
                solid(r,r,.338,.338,'post')
                if i%2==0:shelter.seat(2*r-.181,r,.36)
                shelter.painted_beam(2*r,r,3.156)
                shelter.lattice(0,r,2.861,2*r-.209,.307,9)
                box('檐下绛红',0,r,3.524,2*r+.319,.247,.105,base=True)
                for j in range(3):
                    box('檐下墨绿',r+.061*j,r+.061*j,3.536+.068*j,.381+.139*j,.419,.102)
                for x0 in (-1.,1.):
                    tube('亭柱栗漆',(r*x0,r,2.802),((r-.529)*x0,r,3.215),.04,.063,7)
        box('亭柱栗漆',0,0,3.571,3.546,3.546,.064,.657)
        shelter.roof(3.533,4,3.759,1.717,pi/4)


def slab(x,y,z,rx,ry,h,angle,material='叠石暖灰',tone=1.,n=13,layers=4,flush=False):
    """Weathered bedding planes and offset flaking edges."""
    with at(x,y,z,angle):
        starts=[(i+rand(-.274,.277))*tau/n for i in range(n)]
        shape=[rand(.899,1.095) for i in range(n)]
        dx=rand(-.174,.166);dy=rand(-.151,.132);slope=rand(-.061,.054)
        profiles=[(-.077,.787)]
        cuts=[0]+[(j+rand(-.39,.33))/layers for j in range(1,layers)]+[1.]
        for a,b in zip(cuts,cuts[1:]):
            q=rand(.907,1.036)
            profiles.extend([(a,.946*q),(mix(a,b,.101),1.019*q),(mix(a,b,.745),q),(mix(a,b,.947),q*.969)])
        profiles.append((1.006,.756))
        rows=[]
        for i,(d,w) in enumerate(profiles):
            row=[]
            for j,t in enumerate(starts):
                def r0(x):return copysign(abs(x)**.533,x)
                u,v=r0(cos(t)),r0(sin(t))
                jitter=.019*sin(j*3.749+d*51.09)+rand(-.026,.031)
                r=(w+jitter)*shape[j]
                zz=d+(.019*sin(j*2.67+d*4.47)+slope*u+.023*v)*(.137 if flush else 1)
                row.append((rx*(r*u+dx*d),ry*(r*v+dy*d),zz*h))
            rows.append(row)
        for j in range(n):
            k=(j+1)%n
            for i,(a,b) in enumerate(zip(rows,rows[1:])):
                mm=('跌水暗层' if material=='跌水湿壁' else '崖壁石隙') if i%4==1 and i>1 else material
                t=tone*rand(.94,1.059)*(.896+.151*i/len(rows))
                if i%4==0:t*=.854
                if i%4==3:t*=.911
                pts=[a[k],a[j],b[j],b[k]]
                face(mm,pts,[((u*.637+v*.671)/2.01,(w-.026*u+.042*v)*.743) for u,v,w in pts],t)
            top=(rx*dx,ry*dy,h*1.021)
            topv=[top,rows[-1][k],rows[-1][j]]
            face(material,topv,[(u*.532,v*.532) for u,v,w in topv],tone*.986)
            face(material,[(0,0,-.088*h),rows[0][j],rows[0][k]],t=tone*.573)

def ledge(x,z,width,j):
    # A cut horizontal water lip resting on a recessed damp wall. Keeping
    # the spill edge nearly level makes the long ribbons start at one line.
    n=25
    for i in range(n):
        y=(i/n-.5)*width;y1=y+width/n
        def p(y,dx,h):return (x+dx+.026*sin(y*13.7+j),y,z+h)
        face('湿石',[p(y,-.91,0),p(y1,-.91,0),p(y1,.03,0),p(y,.03,0)],t=.766)
        for dx,dy,h0,h1 in [(.027,.038,.0,-.073),(.038,-.023,-.073,-.177),(-.023,-.211,-.177,-.219),(-.211,-.241,-.219,-1.18)]:
            pts=[p(y,dx,h0),p(y1,dx,h0),p(y1,dy,h1),p(y,dy,h1)]
            face('崖壁挂水',pts,[(v*.48,w*.53) for u,v,w in pts],.721+.143*sin(i*.376))
        # Short strands of moss tucked under the projecting layer.
        if i%3==0:
            for k in range(3):
                y0=y+.033*k
                tube('苔根',p(y0,-.008,-.091),p(y0,-.023,-rand(.129,.348)),.023,.011,4,.642)

def greenery(x,y,z,f=1):
    with at(x,y,z):
        for j in range(4):
            place('水岸 · 莎草'+str((j+1)%3),rand(-.261,.314)*f,rand(-.174,.246)*f,-.046,rand(0,tau),f*rand(.491,.938))
        place('花灌木0',0.,0.,-.107,rand(-pi,pi),(.562*f,.466*f,.373*f))
        for m in range(5):
            a=rand(0,tau)
            length=rand(.242,.937)*f
            p=(rand(-.117,.14),rand(-.214,.189),.029)
            for j in range(9):
                dx=rand(-.056,.045)
                q=(p[0]+cos(a)*.094*exp(-j*.391)+dx,p[1]+sin(a)*.08*exp(-j*.32),.035-length*(j+1)/9)
                tube('苔根',p,q,.007,.005,4,.751)
                with at(*q,a+rand(-.626,.661)+(-1)**j*1.29):
                    l=rand(.051,.114)*f
                    for s in (-1,1):
                        face('嫩叶',[(0,0,0),(l*.41,s*.299*l,-.024),(l,0,-.046),(l*.422,0,-.013)],
                             [(0,.51),(.412,.5+s*.49),(1,.5),(.411,.5)],rand(.57,1.02))
                p=q

def falls():
    with assembly('S7'),group('南院 · 叠石假山',GREEN,*P(*FALL)):
        # The rock mass is deliberately much wider along the shore than
        # the running water. Back faces are also modeled for the bridge view.
        solid(-.473,0,4.749,5.092,'rock')
        solid(.347,-2.93,3.268,1.552,'rock')
        solid(.055,2.306,2.895,.822,'rock')
        for i,(x,y,z,w,d,h,a) in enumerate([
            (-.677,-.13,.057,1.813,1.942,2.241,-.173),(-.893,-.281,1.889,1.719,1.678,1.114,.083),
            (-.768,-.073,2.743,1.276,1.376,1.01,.082),(-.785,-.562,3.565,1.137,1.243,.482,-.068),
            (-.656,-.843,3.892,1.241,1.106,.347,.182),(-.179,-1.037,4.117,1.291,1.049,.284,-.264),
            (-.523,1.884,.133,1.407,1.237,1.727,.1),(-.715,2.016,1.499,1.078,1.119,.782,-.047),
            (-.246,1.841,2.054,1.342,.925,.571,.165),(.026,1.63,2.425,1.131,.681,.602,.182),
            (.164,-2.183,.152,1.467,1.014,1.422,.27),(-.093,-2.021,1.288,1.368,1.048,1.165,.11),
            (-.229,-1.96,2.186,1.121,.913,.973,-.127),(-.353,-1.573,2.952,.915,.87,.436,-.141),
            (1.56,-2.13,.125,1.218,.975,1.252,-.161),(1.66,-1.966,1.177,1.021,.816,.748,.117),
            (1.235,2.198,.06,1.21,.843,1.439,.102),(1.017,2.092,1.236,.971,.889,.802,-.148),
            (1.557,2.27,1.918,.778,.643,.36,.064),(1.851,1.97,.262,.799,.709,1.08,-.131),
            (.462,3.079,.087,1.53,.861,1.159,.369),(.367,2.936,1.037,.842,.771,.571,-.026),
            (-1.667,2.611,.109,1.053,.811,1.33,-.237),(-2.034,1.572,.058,.724,1.016,1.934,.228),
            (-1.971,-1.982,.153,.814,1.107,1.432,.314),(-1.613,-1.585,1.35,.995,.981,.589,-.461),
            (.041,-3.264,.118,1.361,.859,.786,.276),(.985,-3.152,.056,1.48,.897,.618,-.157),
            (1.934,-2.956,.152,.81,.852,.88,-.277),(-.081,3.236,.097,1.113,.797,.48,-.32)]):
            # The low southern buttress is narrow. Seen from the east the end
            # of the beam bridge remains visible under its overhanging cap.
            if y>1.5:
                y=1.21+(y-1.21)*.527
                d*=.699
            if i in (16,17,18,19,20,21,29):x-=.13
            wet=i in (6,14,15,16,17,19,20,26)
            stone='叠石青灰' if i%4==1 else '叠石暖灰'
            tone=rand(.918,1.138)*(.657 if wet else .884 if z<1.91 else 1.)
            slab(x,y,z,w,d,h,a,stone,tone,13,max(3,round(h*4.937)))
        for j,(x,z,w) in enumerate([(1.221,3.415,1.961),(1.884,2.357,2.246),(2.547,1.271,2.689)]):
            slab(x-.946,.026,z-1.356,.778,w*.556,1.293,-.01,'跌水湿壁',.758,14,7,True)
            ledge(x,z,w,j)
        for u,v,z,f in [(.663,1.964,2.76,1.277),(-1.711,2.284,2.003,.811),(-2.284,-1.552,1.789,1.23),
                        (-.946,-1.713,3.911,.813),(.738,-2.324,2.364,.987),(1.724,-2.039,1.834,.884),
                        (1.814,2.177,2.184,1.126),(-1.616,1.097,2.796,.882),(-.021,3.267,1.209,.814),
                        (.834,-3.395,.673,.967),(-2.406,.349,1.551,.892),(-.237,-.088,4.013,.518)]:
            greenery(u,v if v<1.6 else 1.21+(v-1.21)*.551,z,f)
        slab(.497,2.57,1.536,1.097,1.172,.319,.067,'叠石青灰',1.091,16,4)
        slab(1.347,1.613,.158,.912,.872,.405,-.117,'崖壁石隙',.821,16,3)
        slab(1.752,1.591,.111,.812,.718,.293,.219,'叠石青灰',.761,14,3)
        # A willow on the shelf behind the fall screens the centre of the island.
        slab(-1.513,-1.352,.119,.884,.951,1.043,.171,'叠石青灰',.934,13,4)
        place('疏柳1',-1.692,-1.49,1.025,2.027,(.992,.825,.938),(.878,.939,.778))
        cascade.tendrils()
    with assembly('S7'),group('南院 · 三级跌水',GREEN,*P(*FALL),shadow=False):
        for j,(x,z,level,w) in enumerate([(1.221,3.415,2.357,1.708),(1.884,2.357,1.271,1.969),
                                         (2.547,1.271,.197,2.293)]):cascade.break_up(x,z,level,w,j)

def build(white_bridge):
    with assembly('S6'):
        with group('南院 · 柳塘和池岸',GREEN):
            shoreline()
            shoals()
            crossing()
            plaque()
        cascade.margin(slab)
        marker()
        white_bridge(*BRIDGE)
    falls()
    square_pavilion()
