"""北院东廊。白墙漏窗、临水的敞厅和石台各有独立剖面。"""
from finishes import *

mat('水榭乌木','36251b','chalk.jpg',.634,.51)
mat('水榭金箔','c39d59','granite.jpg',.803,.43,.29)
mat('门廊石板','968b7d','granite.jpg',1.39,.816)
mat('灰砖墙脚','777777','chalk.jpg',1.416,.935)
mat('镂空青砖','3f4442','chalk.jpg',.724,.777)
mat('廊椅木色','623926','chalk.jpg',1.592,.55)

# Local X tracks the length of the gallery toward the south. +Y faces the pond.
CENTER=(864.66,434.32)
def moon_window(x,y,z):
    # The dark brick lattice surrounds a deep, unobstructed circular view.
    # The sill and both front and pond-facing rims have real thickness.
    with at(x,y,z):
        profile=[(.361,-.065),(.358,-.083),(.343,-.105),(.313,-.109),(.298,-.094),
                 (.232,-.094),(.205,-.087),(.198,-.066),(.198,.084),
                 (.21,.098),(.319,.098),(.336,.116),(.354,.103),(.361,.066),(.361,-.065)]
        for i in range(64):
            t0=i*tau/64;t1=t0+tau/64
            def p(radius,offset,t):return (radius*cos(t),offset,radius*sin(t))
            for j,((a,b),(c,d)) in enumerate(zip(profile,profile[1:])):
                k='板岩' if j in (5,6,7,8) else '镂空青砖'
                shade=(.927 if j==7 else .793) if 5<=j<=8 else .64
                face(k,[p(a,b,t0),p(a,b,t1),p(c,d,t1),p(c,d,t0)],
                     [(i*.012,j*.04),((i+1)*.012,j*.04),((i+1)*.012,j*.04+.04),(i*.012,j*.04+.04)],shade)
        for j in range(8):
            t=(j+.5)*pi/4
            oval('铜',.324*cos(t),-.112,.324*sin(t),.011,.007,.011,.731,7,4)

def grille(x,y,z,side=.578,opening=False):
    """A clipped square opening with an inset diamond-and-cross lattice."""
    r=side;chamfer=.136
    out=[(-r,-r+chamfer),(-r+chamfer,-r),(r-chamfer,-r),(r,-r+chamfer),
         (r,r-chamfer),(r-chamfer,r),(-r+chamfer,r),(-r,r-chamfer)]
    for i,p in enumerate(out):
        q=out[(i+1)%8]
        tube('镂空青砖',(x+p[0],y,z+p[1]),(x+q[0],y,z+q[1]),.072,N=8)
    for a in (-1,1):
        for b in (-1,1):
            # Plaster closes each small corner, leaving the opening octagonal.
            edge=[(a*r,b*r),(a*(r-.15),b*r),(a*r,b*(r-.15))]
            for dy in (-.1,.1):
                face('灰泥',[(x+u,y+dy,z+v) for u,v in edge])
            p,q=edge[1:]
            face('阴缝',[(x+p[0],y-.1,z+p[1]),(x+p[0],y+.1,z+p[1]),(x+q[0],y+.1,z+q[1]),(x+q[0],y-.1,z+q[1])])
    for i in range(-4,5):
        for s in (-1,1):
            o=i*.212
            xa=max(-r,o-r);xb=min(r,o+r)
            p=(x+xa,y,z+s*(xa-o));q=(x+xb,y,z+s*(xb-o))
            if opening and abs(o)<.349*sqrt(2.):
                # Intersect both diagonals with the outside of the ring.
                a=sqrt((.349**2-o*o*.5)*.5)
                for t0,t1 in ((xa,o*.5-a),(o*.5+a,xb)):
                    if t1>t0:
                        tube('镂空青砖',(x+t0,y,z+s*(t0-o)),(x+t1,y,z+s*(t1-o)),.021,N=5)
            else:tube('镂空青砖',p,q,.021,N=5)
    if opening:moon_window(x,y,z)
    for a in (-1,1):
        box('镂空青砖',x+r*a,y,z-r,.039,.199,r*2)
        box('镂空青砖',x,y,z+r*a-.022,r*2,.199,.043)
def fret_tile(x,y,z,w,reflection=1):
    with at(x,y,z):
        for s in [-1,1]:
            p=[(u*w*s,0,v) for u,v in [(0,.097),(.48,.097),(.48,.439),(.146,.439),(.146,.225),(.337,.225),(.337,.339),(.253,.339)]]
            chain('水榭乌木',p,.028,5)
            for v in (.037,.495):
                box('水榭金箔',s*.245*w,.02*reflection,v,.506*w,.017,.014)
            chain('水榭乌木',[(0,0,.389),(.082*w*s,0,.389),(.082*w*s,0,.167)],.021,4)
def pillar(x,y,z=0.4):
    box('灰砖墙脚',x,y,z,.467,.46,.141,base=True)
    col('门廊石板',x,y,z+.113,.247,.126,12,r2=.211)
    col('水榭乌木',x,y,z+.214,.16,3.511,16)
    col('水榭金箔',x,y,z+2.994,.174,.021,16)
    col('水榭乌木',x,y,z+3.0,.181,.296,16)
    box('青绿',x,y,z+3.108,.442,.436,.231,.633)
    for i in (-1,1):
        with at(x,y,z,0 if i>0 else pi/2):
            for j in (-1,1):
                tube('水榭乌木',(0.,0.,2.909),(.544*j,0.,3.445),.089,.055,7)
                box('黑木',j*.271,0,3.283,.628,.261,.123,base=True)
                box('水榭金箔',j*.424,0,3.371,.307,.278,.022)
    solid(x,y,.382,.383,'post')
def stone_deck():
    # Low deck over the water. The open space below is visible from the bridge.
    for x in seql(-3.107,3.107,5):
        box('灰砖墙脚',x,3.594,.063,.409,.43,.301)
    box('灰砖墙脚',0,2.207,.196,6.65,3.59,.201,.932,base=True)
    box('汉白玉',0,2.191,.337,6.82,3.721,.096,.716,base=True)
    for i in range(9):
        x=(i-4)*.745
        for j in range(4):
            box('门廊石板',x,3.606-.902*j,.43,.736,.893,.046,.88+.068*((i+j)%3))
    step(0,2.191,6.785,3.708,.476)
    # Hollow spaces under the stone rails and paired chamfers at every joint.
    nodes=[(-3.209,1.613),(-3.209,3.908),(-1.11,3.908),(1.11,3.908),(3.209,3.908),(3.209,1.613)]
    for (x,y),(xx,yy) in zip(nodes,nodes[1:]):
        L=hypot(xx-x,yy-y)
        with at((x+xx)/2,(y+yy)/2,0,atan2(yy-y,xx-x)):
            box('汉白玉',0,0,.472,L,.198,.083,.84)
            box('汉白玉',0,0,.783,L,.106,.131,.918,base=True)
            box('浅赭石',0,0,.902,L,.116,.031,.895,base=True)
            box('汉白玉',0,0,.936,L,.135,.071,.931,base=True)
            for x0 in (-.282*L,.282*L):
                box('汉白玉',x0,0,.541,.091,.093,.286,.964)
                box('雕花',x0,0,.742,.148,.114,.053)
            solid(0,0,L,.19,'balustrade')
    for x,y in nodes:
        box('汉白玉',x,y,.457,.288,.29,.678,.961,base=True)
        box('汉白玉',x,y,.467,.349,.342,.131,.844)
        box('雕花',x,y,1.116,.309,.309,.063)
        box('汉白玉',x,y,1.178,.264,.266,.109)
        box('雕花',x,y,1.285,.28,.284,.031)
        for s in (-1,1):
            box('汉白玉',x,y+s*.147,.702,.158,.013,.309,.798)
            oval('雕花',x,y+s*.162,.866,.046,.024,.079,.96,7,4)
        solid(x,y,.295,.295,'post')
def hall(roof):
    with group('北院 · 水榭',GREEN,*P(*CENTER),pi*.5):
        box('灰砖墙脚',0,.321,.016,6.37,3.71,.352)
        box('门廊石板',0,.35,.348,6.438,3.766,.065)
        step(0,.35,6.431,3.752,.414)
        for x in seql(-3.018,3.018,9):
            line('阴缝',(x,-1.487),(x,1.79),.012,.415,.62)
        for y in (-1.,-.35,.3,.95):
            line('阴缝',(-3.18,y),(3.18,y),.009,.416,.61)
        stone_deck()
        for sy in (-1,1):
            y=sy*1.384+.288
            for x in (-2.738,2.738):pillar(x,y)
            box('水榭乌木',0,y,3.512,5.736,.364,.548,base=True)
            for z in (3.534,3.728,4.003):
                box('水榭金箔',0,y+sy*.193,z,5.606,.021,.017)
            for x in seql(-2.231,2.231,7):
                place('花窗 · 金漆缠枝',x,y+sy*.203,3.862,scale=(1.16,1,1.198))
                fret_tile(x,y,2.973,.738,sy)
            box('水榭乌木',0,y,2.99,5.73,.069,.072,base=True)
            for x in seql(-2.393,2.393,11):
                with at(x,y+sy*.052,0):
                    box('青绿',0,sy*.203,4.031,.15,.52,.123,.624,base=True)
                    box('黑木',0,sy*.421,4.131,.217,.311,.105,base=True)
                    box('水榭金箔',0,sy*.486,4.103,.139,.067,.032)
        # Open gables with cut-throughs for the two adjoining galleries.
        for s in (-1,1):
            x=s*3.061
            for k in (-1,1):
                box('灰泥',x,.299+k*1.585,.415,.289,.77,3.913,grad=.841)
                box('灰砖墙脚',x,.299+k*1.585,.412,.356,.781,.303)
                solid(x,.299+k*1.585,.301,.777)
            box('灰泥',x,.3,3.223,.292,4.047,1.148,base=True)
            for sx in (x-.144,x+.144):
                face('灰泥',[(sx,-1.724,4.235),(sx,2.324,4.235),(sx,.3,5.517)])
            box('水榭乌木',x,.3,3.115,.348,2.582,.141,base=True)
            for sy in (-1,1):
                box('水榭乌木',x,.3+sy*1.126,.401,.347,.082,2.747)
                tube('黑木',(x,.277,5.403),(x,.277+sy*2.183,4.149),.11,N=8)
        for x in seql(-3.24,3.24,33):
            for s in (-1,1):
                tube('黑木',(x,.3,5.294),(x,.3+s*2.254,4.204),.056,N=6)
        for j in range(10):
            y=.299+(j-4.5)*.458
            h=4.017+1.071*max(.0,1.-abs(y-.3)/2.32)**1.38
            box('水榭乌木',0,y,h,6.07,.466,.071,.84+.051*(j%4),base=True)
        roof(0,.287,7.792,5.191,4.323,1.27)
        for s in (-1,1):
            tube('檐脊',(s*3.36,.299,5.594),(s*3.923,.299,5.856),.123,.068,9)
def south_wall(roof):
    # A pair of dark brick screens with a view through to the pavilion.
    with group('北院 · 东廊南段',GREEN,*P(*CENTER),pi*.5):
        a,b=3.145,8.713
        w=b-a;x=(a+b)/2
        box('灰砖墙脚',x,.06,.023,w,2.86,.261)
        box('门廊石板',x,.06,.274,w,2.86,.057)
        step(x,.06,w,2.85,.331)
        for side in (-1,1):
            y=side*1.218+.09
            box('水榭乌木',x,y,2.694,w,.234,.386,base=True)
            for j in range(3):
                u=a+.5*w*j
                col('黑木',u,y,.286,.114,2.636,10)
                col('基石',u,y,.297,.156,.209,10)
                solid(u,y,.258,.254,'post')
            if side<0:
                for j in range(6):
                    fret_tile(a+(j+.5)*w/6,y,2.143,w/6)
                continue
            for j in range(2):
                m=a+w*(j+.5)/2
                # A timber rail sits behind the wall, with the round
                # opening just below the standing eye level on the floor.
                zc=1.916
                for h,z in ((zc-.853,.335),(2.817-zc-.523,zc+.523)):
                    box('灰泥',m,y,z,w/2-.105,.204,h,grad=.888)
                for s in (-1,1):
                    box('灰泥',m+s*.931,y,zc-.548,.837,.207,1.123)
                box('灰砖墙脚',m,y,.293,w/2-.123,.271,.413)
                for z in (.665,.714):box('板岩',m,y,z,w/2-.055,.283,.038)
                grille(m,y,zc,.54,j==0)
            solid(x,y,w,.229)
        roof(x,.107,w+.29,3.452,3.07,.814)
def build(roof,gallery):
    hall(roof)
    with assembly('N6'):
        y0=418.391;y1=CENTER[1]-3.116/S
        gallery('北院 · 东廊北段',CENTER[0],(y0+y1)*.5,pi/2,(y1-y0)*S)
        south_wall(roof)
