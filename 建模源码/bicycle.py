"""The parked bicycles visible either side of the sheltered walk."""
from finishes import *
rubber=mat('单车 · 轮胎','191d1d',rough=.878)
spoke=mat('单车 · 细辐条','838985',rough=.36,metal=.484)
leather=mat('单车 · 车座','2c2926',rough=.597)
enamel=mat('单车 · 烤漆','243938',rough=.345,metal=.39)
rack=mat('单车 · 车筐','292e2b',rough=.463,metal=.263)
steel=mat('单车 · 不锈钢','c3c3ba',rough=.277,metal=.556)
rear='校道 · 二六车'
city='校道 · 前筐车'

def circle_z(x,y,z,r,a=0,b=tau,n=36):
    return [(x+r*cos(t),y,z+r*sin(t)) for t in seql(a,b,n+1)]
def axle(k,x,z,y0,y1,r):
    tube(k,(x,y0,z),(x,y1,z),r,N=10,caps=True)
def wheel(x,is_front):
    z=.341
    for k,r,rad in ((rubber,.317,.024),(steel,.293,.009),(rubber,.287,.0039)):
        # A turned section rather than disconnected tubes.
        last=None
        for t in seql(0,tau,41):
            ring=[(x+(r+rad*cos(g))*cos(t),rad*sin(g),z+(r+rad*cos(g))*sin(t))
                  for g in seql(0,tau,9)]
            if last:
                for i in range(8):face(k,[last[i],ring[i],ring[i+1],last[i+1]])
            last=ring
    axle(steel,x,z,-.075,.075,.012)
    axle('支架',x,z,-.043,.043,.022)
    for j in range(32):
        a=j*tau/32;b=a+(.621 if j%4<2 else -.621)
        tube(spoke,(x+.019*cos(b),(-1)**j*.026,z+.019*sin(b)),
                   (x+.287*cos(a),0,z+.287*sin(a)),.00156,N=4)
    # Fender extends farther down behind the rear wheel.
    pts=circle_z(x,0,z,.359,pi*.281 if is_front else .503,pi*1.077,26)
    for a,b in zip(pts,pts[1:]):
        face('支架',[add(a,(0,-.032,0)),add(b,(0,-.032,0)),add(b,(0,.032,0)),add(a,(0,.032,0))])
        for s in (-1,1):tube(steel,add(a,(0,.032*s,0)),add(b,(0,.032*s,0)),.005,N=4)
    for s in (-1,1):
        tube(spoke,(x,s*.05,z),(x-.348,s*.031,z+.079),.0032,N=5)
def basket():
    # Rounded wire basket with a rolled lip and woven sides.
    def loop(t):
        pts=[]
        for j,(a,b) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            x=.594+.013*t+a*(.101+t*.029);y=b*(.124+.032*t)
            pts.extend(arcpoints(x,y,.039,j*pi/2,(j+1)*pi/2,4,.738+t*.264))
        return pts+[pts[0]]
    lower=loop(0);upper=loop(1)
    for j in range(20):
        for f in (seql(0,.937,16) if j%5==4 else (0,.5)):
            tube(rack,mixv(lower[j],lower[j+1],f),mixv(upper[j],upper[j+1],f),.00149,N=3)
    for t in seql(.03,.976,9):chain(rack,loop(t),.00155,3)
    for t in (0,1):chain(rack,loop(t),.0062,6)
    box(rack,.597,0,.733,.247,.303,.007)
    for y in (-.058,.058):
        tube(rack,(.549,y,.341),(.625,y,.736),.0057,N=5)
        tube(rack,(.35,y/2,.884),(.446,y,.953),.006,N=5)
def body(model):
    classic=model==rear
    with group(model,PATH,asset=True,detail='streetmetal'):
        wheel(-.538,False)
        bb=(-.081,0,.286);post=(-.218,0,.718);head=(.369,0,.823)
        down=(.417,0,.632)
        tube(enamel,bb,post,.0184,N=10)
        tube(enamel,head,down,.022,N=9)
        tube(enamel,bb,down,.023,N=8)
        p=(-.204,0,.674) if classic else (-.124,0,.422)
        if classic:tube(enamel,p,(.377,0,.785),.017,N=8)
        else:
            chain(enamel,[p,(-.003,0,.458),(.131,0,.529),(.371,0,.772)],.022,8)
            tube('磁白',(.145,0,.544),(.302,0,.702),.0223,N=8)
        for s in (-1,1):
            tube(enamel,(-.538,.047*s,.341),post,.01,N=7)
            tube(enamel,(-.538,.047*s,.341),bb,.011,N=7)
            # Rear carrier, lamp, two arms and a spring clamp.
            tube(steel,(-.538,.058*s,.343),(-.667,s*.071,.733),.006,N=5)
            tube(rack,(-.781,s*.073,.731),(-.276,s*.073,.731),.008,N=6)
            tube(rack,(-.276,s*.073,.731),(-.194,0,.651),.007,N=6)
            tube(rack,(-.543,s*.061,.741),(-.739,s*.061,.761),.005,N=5)
        for x in seql(-.781,-.309,6):axle(rack,x,.731,-.073,.073,.0045)
        box('红漆',-.79,0,.665,.028,.077,.057)
        tube(steel,post,(-.254,0,.847),.015,N=9)
        oval(leather,-.283,0,.869,.107,.094,.041,n=16,m=7)
        oval(leather,-.184,0,.869,.103,.044,.026,n=13)
        # Chain, guard and oppositely phased pedals.
        axle(steel,bb[0],bb[2],-.081,.081,.026)
        axle('支架',-.538,.341,.041,.051,.041)
        chain(steel,circle_z(bb[0],.061,bb[2],.091,n=27),.007,5)
        for a in seql(0,1.6*pi,5):
            tube(steel,(-.081,.063,.286),(-.081+.091*cos(a),.063,.286+.091*sin(a)),.006,N=5)
        for s in (-1,1):
            tube(rubber,(-.081,.058,.286+s*.095),(-.538,.058,.341+s*.042),.006,N=5)
            p=(-.081+s*.147,.083*s,.286+.059*s)
            tube(steel,(-.081,.082*s,.286),p,.009,N=7)
            axle(steel,p[0],p[2],.082*s,.196*s,.007)
            box(rubber,p[0],.154*s,p[2]-.012,.073,.092,.025)
            for off in (-.035,.035):box('黄漆',p[0]+off,.153*s,p[2]-.006,.004,.069,.01)
        tube(enamel,(-.187,-.036,.291),(-.337,-.198,.017),.009,N=6)
        box(rubber,-.337,-.198,.001,.053,.022,.017)
        # Front assembly is parked with a small steering angle.
        turn=.097 if classic else -.132
        with at(.399-.399*cos(turn),-.399*sin(turn),0,turn):
            wheel(.549,True)
            for s in (-1,1):
                chain(enamel,[(.549,.051*s,.341),(.494,.054*s,.398),
                              (.44,.051*s,.565),(.419,.018*s,.633)],.012,7)
                tube(steel,(.321,0,.98),(.298,s*.173,1.027),.014,N=7)
                tube(steel,(.298,s*.173,1.027),(.245,s*.217,1.036),.014,N=7)
                tube(rubber,(.245,s*.217,1.036),(.147,s*.262,1.046),.021,N=8,caps=True)
                tube(steel,(.253,s*.207,1.016),(.172,s*.286,.991),.006,N=6)
                chain(rubber,[(.243,s*.189,1.019),(.338,s*.137,.952),(.427,s*.131,.869),
                              (.425,s*.105,.751),(.406,s*.043,.695),(.429,s*.02,.631)],.0031,4)
            tube(steel,head,(.321,0,.98),.016,N=9)
            oval(steel,.268,.167,1.073,.035,.037,.028,n=10)
            if not classic:basket()

def park(name,x,y,z,a,scale=1):
    with at(x,y,z,a):
        place(name,scale=scale)
        solid(0,0,1.743*scale,.35*scale,'post')
        solid(.403*scale,0,.489*scale,.503*scale,'post')
