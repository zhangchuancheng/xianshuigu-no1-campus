from finishes import *
from grandstand import stands
import running
def fence(p,q,height=3.35,panel=3.17,base=.055,heavy=False):
    x,y=p[:2];u,v=q[:2]
    length=hypot(u-x,v-y)
    n=max(1,round(length/panel))
    with at(x,y,0,atan2(v-y,u-x)):
        wall('铁网',0,0,length,0,base,height,uv=uvrect(length/1.22,height/1.22))
        for z in [base,base+height-.027]:
            box('栏杆',length/2,0,z,length,.057,.055)
        for i in range(n+1):
            xx=i*length/n
            box('栏杆',xx,0,0,.075,.077,height+.097)
            if heavy:
                box('石灰',xx,0,.0,.24,.27,.26)
                box('檐口',xx,0,.246,.29,.315,.086)
    hitline(p,q,.108,'fence')
def net(p,q,height=1.01,base=.038):
    x,y=p[:2];u,v=q[:2];length=hypot(u-x,v-y)
    for a,b in [(x,y),(u,v)]:col('栏杆',a,b,0,.05,height+.19,7)
    tube('磁白',(x,y,height+base),(u,v,height+base),.028,N=6)
    wall('绳网',x,y,u,v,base,height,uv=uvrect(length/.88,height/.88),t=.48)
    hitline(p,q,.09,'fence')

def football_goal(x,y,a):
    # Slight sag between the welded white uprights and the rear anchors.
    with at(x,y,0,a):
        w=7.32;h=2.602
        for s in (-1,1):
            xx=s*w/2
            col('磁白',xx,0,.102,.061,h-.102,13)
            col('磁白',xx,0,.093,.084,.151,13,r2=.071)
            tube('磁白',(xx,0,.159),(xx,-2.04,.159),.045,N=10,caps=True)
            tube('磁白',(xx,0,h),(xx,-.876,h),.039,N=10,caps=True)
            tube('磁白',(xx,-.872,h),(xx,-2.04,.157),.039,N=9)
            tube('磁白',(xx,0,h-.463),(xx,-.512,h),.019,N=7)
            for z0 in (.436,.893,1.384,1.923,2.461):
                col('窗框',xx,0,z0,.067,.022,10)
                tube('铝',(xx,-.044,z0),(xx,-.109,z0),.011,N=5,caps=True)
            for j in range(7):
                v0=j/7;v1=(j+1)/7
                def side_uv(t):
                    return -2.04+1.169*t,.149+(h-.149)*t
                y0,z0=side_uv(v0);y1,z1=side_uv(v1)
                face('绳网',[(xx,0,z0),(xx,y0,z0),(xx,y1,z1),(xx,0,z1)],
                     [(0,2.452*v0),(-y0*.922,2.452*v0),(-y1*.922,2.452*v1),(0,2.452*v1)])
            for d in (-1.799,-1.846):
                tube('铝',(xx-.067,d,.163),(xx+.067,d,.163),.014,N=7)
            solid(xx,-1.0,.133,2.125,'fence')
        tube('磁白',(-w/2-.051,0,h),(w/2+.051,0,h),.061,N=14,caps=True)
        tube('磁白',(-w/2,-2.039,.152),(w/2,-2.039,.152),.04,N=10)
        def point(u,v,top=False):
            span=sin(u*pi)
            if top:return (w*(u-.5),-.871*v,h-.137*span*v-.039*sin(v*pi)*span)
            dy=span*(.145+.119*cos(2*pi*u+.48))*(sin(pi*v)**.88)
            return (w*(u-.5),-2.036+1.165*v-dy,.151+(h-.151-.137*span)*v)
        for i in range(18):
            u0,u1=i/18,(i+1)/18
            tube('磁白',point(u0,1),point(u1,1),.014,N=6)
            tube('窗框',point(u0,.0,True),add(point(u0,0,True),(0,-.078,-.033)),.009,N=5)
            for top in (False,True):
                m=4 if top else 8
                for j in range(m):
                    v0,v1=j/m,(j+1)/m
                    pts=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]
                    face('绳网',[point(u,v,top) for u,v in pts],
                         [(u*6.8,v*(.8 if top else 2.5)) for u,v in pts])
        hitline((-w/2,-2.018),(w/2,-2.018),.095,'fence')

def field():
    # First-lane measurement line = 2*84.39 + 2π*(36.50+.30) m.
    with group(label(23),SPORT,*P(416.1,535)):
        running.surface()
        running.pitch()
        z=.1048
        line('白线',(-34,0),(34,0),.101,z,.827);ring('白线',0,0,9.15,.101,z,n=72,t=.817)
        disk('白线',0,0,.149,z+.0004,t=.826,n=18)
        for x in [-34,34]:
            line('白线',(x,-52.5),(x,52.5),.116,z)
        for a in [pi,0]:
            with at(a=a):
                line('白线',(-34,-52.5),(34,-52.5),.113,z)
                for width,depth in [(40.32,16.5),(18.32,5.5)]:
                    walkline('白线',[(-width/2,-52.5),(-width/2,-52.5+depth),(width/2,-52.5+depth),(width/2,-52.5)],.112,z)
                disk('白线',0,-41.5,.15,z,n=14)
                angle=asin(5.5/9.15)
                ring('白线',0,-41.5,9.15,.107,z,angle,pi-angle,26)
                ring('白线',-34,-52.5,1,.104,z,0,pi/2,12)
                ring('白线',34,-52.5,1,.104,z,pi/2,pi,12)
                football_goal(0,-52.5,0)
    running.perimeter()

def support(dual):
    with group('篮球架 · '+('双向' if dual else '单向'),SPORT,asset=True):
        col('绿漆',0,0,.02,.153,2.71,14)
        col('磁白',0,0,2.71,.108,1.13,14)
        col('绿漆',0,0,.047,.196,.29,12)
        col('暗框',0,0,.005,.235,.035,12)
        col('绿漆',0,0,.039,.202,.062,12)
        for a0 in range(4):
            t=a0*pi*.5+pi*.25
            col('铝',.19*cos(t),.19*sin(t),.039,.024,.047,6)
        for z in (.126,.348,2.358,2.637):
            col('绿漆',0,0,z,.163,.042,12)
        col('磁白',0,0,3.819,.113,.058,12,.907,r2=.085)
        for a in ([0,pi] if dual else [0]):
            with at(a=a):
                tube('磁白',(0,0,2.47),(1.69,0,3.36),.066,N=8)
                tube('磁白',(0,0,3.53),(1.66,0,3.35),.049,N=7)
                for s in [-1,1]:
                    tube('磁白',(0,0,3.67),(1.63,s*.84,3.91),.033,N=6)
                    tube('磁白',(1.31,0,3.22),(1.65,s*.67,3.019),.027,N=6)
                for y0 in (-.725,.725):
                    tube('磁白',(1.629,y0,3.004),(1.629,y0,3.937),.021,N=7)
                    box('磁白',1.638,y0,3.87,.063,.117,.087)
                    for ht in (3.018,3.901):
                        tube('铝',(1.618,y0,ht),(1.719,y0,ht),.021,N=7,caps=True)
                box('玻板',1.678,0,2.9,.052,1.812,1.067)
                for w,z,h,r in [(1.81,2.9,1.07,.044),(.606,3.015,.465,.041)]:
                    for s in [-1,1]:
                        box('白线',1.72,s*(w-r)*.5,z,.048,r,h)
                    for v in [z,z+h-r]:box('白线',1.722,0,v,.048,w,r)
                # Backboard cushion, bolted rim plate and alternating mesh knots.
                box('绿漆',1.687,0,2.862,.104,1.817,.044,base=True)
                box('红漆',1.737,0,2.938,.057,.181,.137,base=True)
                box('红漆',1.821,0,3.025,.196,.158,.042,base=True)
                for s in (-1,1):
                    tube('红漆',(1.765,s*.051,2.955),(1.967,s*.171,3.037),.016,N=6)
                chain('红漆',arcpoints(2.097,0,.227,0,tau,32,3.055),.014,8)
                rows=[(3.044,.221),(2.978,.218),(2.903,.188),(2.832,.158),(2.762,.142),
                      (2.697,.131),(2.639,.133)]
                def knot(j,i):
                    hz,r=rows[j]
                    a=(i+.5*(j%2))*tau/12
                    return (2.097+cos(a)*r,sin(a)*r,hz+.006*sin(3*a+j*.215))
                for i in range(12):
                    p0=knot(0,i)
                    tube('红漆',p0,add(p0,(0,0,.018)),.006,N=4)
                    for j in range(1,len(rows)):
                        p=knot(j-1,i)
                        for shift in (0,(-1)**j):
                            tube('绳白',p,knot(j,i+shift),.0047 if j<3 else .0041,N=4)
                    tube('绳白',knot(6,i),knot(6,i+1),.0047,N=4)
def basketball():
    mat('绳白','e9e4d5')
    support(False);support(True)
    # A complete court and one half court share a double-ended post.
    # The half circle at the east sideline is visible beneath the trees.
    with group(label(25),SPORT,*P(574.3,571.36)):
        w=43.09;depth=68.92
        rect('界外',0,0,w,depth,.043,.856)
        step(0,0,w,depth,.043)
        for i in range(4):
            with at(y=(i-1.5)*16.97):
                rect('球场',0,0,42.846,14.97,.048,.978 if i%2 else 1)
                step(0,0,42.846,14.97,.048)
                for x,kind in [(-21.317,'单向'),(7.121,'双向')]:
                    place('篮球架 · '+kind,x,0,.047)
                    solid(x,0,.36,.36)
                # Mark a lane in its own coordinate frame at each backboard.
                half=13.768;mid=-7.098;side=7.348
                for s in (-1,1):
                    line('球场褪漆线',(mid-half,s*side),(21.28,s*side),.059,.052,.922)
                    for a in (mid+half,mid+half+.908):
                        line('球场褪漆线',(a,s*side),(a,s*(side-.24)),.042,.054,.89)
                rect('界外',mid,0,.065,side*2,.052)
                disk('界外',mid,0,1.786,.052,n=40)
                ring('球场褪漆线',mid,0,1.786,.053,.055,n=40)
                line('球场褪漆线',(mid,-side),(mid,side),.054,.055)
                line('球场褪漆线',(21.264,-side),(21.264,side),.053,.055)
                for j in range(28):
                    a=pi/2+j*pi/28;b=a+pi/28
                    face('界外',[(21.247,0,.052),
                         (21.247+1.765*cos(b),1.765*sin(b),.052),
                         (21.247+1.765*cos(a),1.765*sin(a),.052)])
                ring('球场褪漆线',21.247,0,1.765,.057,.055,pi/2,3*pi/2,28)
                for x0,a in ((mid-half,0),(mid+half,pi),(7.565,0)):
                    with at(x0,0,0,a):
                        length=5.766;key=2.421
                        rect('界外',length*.5,0,length,key*2,.052,.936)
                        line('球场褪漆线',(0,-side),(0,side),.055,.055)
                        line('球场褪漆线',(length,-key),(length,key),.059,.055)
                        ring('球场褪漆线',length,0,1.766,.054,.055,n=36)
                        for sy in (-1,1):
                            line('球场褪漆线',(0,key*sy),(length,key*sy),.055,.055)
                            for q in (1.756,2.618,3.509,4.431):
                                line('球场褪漆线',(q,key*sy),(q,(key+.201)*sy),.055,.055)
                            line('球场褪漆线',(0,6.516*sy),(-.192,6.516*sy),.052,.055)
                            line('球场褪漆线',(0,6.283*sy),(1.635,6.283*sy),.055,.055)
                        ring('球场褪漆线',1.635,0,6.283,.058,.055,-pi/2,pi/2,48)
                        ring('球场褪漆线',1.635,0,1.235,.052,.055,-pi/2,pi/2,24)
                for x in seql(-20,19.72,14):
                    line('阴缝',(x,-8.11),(x+.29,-8.14),.014,.051)
        for y in (-35.037,35.713):
            for x in (seql(-20.51,19.85,22) if y<0 else seql(-19.963,20.345,22)):
                col('黑漆',x,y,0,.066,.741,12)
                col('暗框',x,y,.014,.11,.066,12)
                col('黑漆',x,y,.741,.066,.031,12,r2=.029)
                for z in (.15,.406,.65):col('黄漆',x,y,z,.068,.097,12)
                solid(x,y,.132,.132)
    # Three independent poles at the end of the main east-west path.
    # The stepped apron stays north of the row of basketball bollards.
    with group('升旗台与旗杆',SPORT,*P(533.49,489.27)):
        box('门石座',0,0,.025,3.927,7.292,.463)
        box('门石',0,0,.488,3.964,7.338,.071,.96,base=True)
        for j in range(3):
            x=2.867-.354*j;h=.182*(j+1)+.013
            box('门石座',x,0,.018,.357,5.482,h-.041)
            box('门石',x+.007,0,h-.024,.372,5.508,.024)
            step(x,0,.361,5.49,h)
            for a in (.098,.148):line('阴缝',(x+a,-2.674),(x+a,2.674),.012,h+.002,.781)
        step(0,0,3.978,7.348,.559)
        for i in (-1,0,1):
            y=i*2.289
            H=13.45 if i==0 else 12.04
            col('铝',-.49,y,.559,.093,H,16,r2=.052)
            col('铝',-.49,y,.559,.172,.34,12)
            oval('老金',-.49,y,H+.622,.104,.104,.104,1,11,7)
            solid(-.49,y,.34,.34)
            for z in (1.023,1.704):
                col('暗框',-.49,y,z,.099,.042,10)
                tube('铝',(-.395,y,z),(-.314,y,z+.069),.017,N=7)
            tube('绳白',(-.319,y,1.084),(-.421,y,H+.517),.005,N=5)
        for s in (-1,1):
            for x in (-1.89,1.89):col('铝',x,s*3.621,.549,.041,.817,9)
            for z in (.934,1.361):tube('铝',(-1.89,s*3.621,z),(1.89,s*3.621,z),.029,N=8)
            solid(0,s*3.621,3.81,.081,'rail')
        with at(-.484,0,13.951,1.90):
            def point(u,v,off=0):
                return (u*2.75,.19*sin(9*u-.57*v)*u+.08*sin(4*u)*sin(3*v)+off,-1.83*v-.31*u+.094*u*sin(7*u-1.2*v))
            for i in range(32):
                for j in range(9):
                    v=j/9;v1=(j+1)/9;u=i/32;u1=(i+1)/32
                    face('旗面',[point(u,v1),point(u1,v1),point(u1,v),point(u,v)])
            for u,v,r,d in [(5/30,5/20,.15,-pi/2),(10/30,2/20,.05,atan2(3,-5)),(12/30,4/20,.05,atan2(1,-7)),(12/30,7/20,.05,atan2(-2,-7)),(10/30,9/20,.05,atan2(-4,-5))]:
                for s in [-.011,.011]:
                    def star(i):
                        rad=r*(.382 if i%2 else 1.)
                        return point(u+rad*cos(d+i*pi/5)/1.5,v+rad*sin(d+i*pi/5),s)
                    for i in range(10):face('旗星',[point(u,v,s),star(i),star(i+1)])
    with group(label(26),SPORT,*P(676.155,733.422)):
        w=18.717;d=43.971
        rect('界外',0,0,w,d,.031,.96)
        rect('球场',0,0,13.96,28.46,.043,.98)
        for x in [-5.485,-4.115,4.115,5.485]:line('白线',(x,-11.89),(x,11.89),.06,.058)
        for s in [-1,1]:
            line('白线',(-5.485,s*11.89),(5.485,s*11.89),.068,.058)
            line('白线',(-4.115,s*6.4),(4.115,s*6.4),.061,.058)
            fence((-w/2,s*d/2),(w/2,s*d/2),3.11)
            for e in [-1,1]:
                fence((s*w/2,e*d/2),(s*w/2,e*1.56),3.11)
        net((-6.45,0),(6.45,0))
        line('白线',(0,-6.4),(0,6.4),.05,.058)
def sports():
    field()
    stands()
    basketball()
