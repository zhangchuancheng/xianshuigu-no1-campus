"""06 阶梯教室。球场和图书馆方向可见的弧面、高窗和两端门厅。"""
from finishes import *
import wings

CENTRE=(712.85,578.97)
RADIUS=24.318
CROWN=7.748
SECTORS=38
DA=pi*.5/SECTORS
SLITS=(7,9,11,18,20,22,29,31,33)
LARGE=(14,25)
mat('阶梯教室 · 深窗框','35403e','chalk.jpg',1.462,.48,.171)
mat('阶梯教室 · 釉砖','633e38','granite.jpg',.881,.428,norm=.139)
mat('阶梯教室 · 卷材','837d75','bitumen.jpg',13.964,.919,norm=.392)
mat('阶梯教室 · 叶脉','af764c','veins.jpg',rough=.762,kind='bloom')
mat('阶梯教室 · 红梢','995038','veins.jpg',rough=.792,kind='bloom')
mat('阶梯教室 · 藤叶','6c752e','veins.jpg',rough=.727,kind='bloom')
mat('阶梯教室 · 老藤叶','473f22','veins.jpg',rough=.81,kind='bloom')
FRAME='阶梯教室 · 深窗框'
PLINTH='阶梯教室 · 釉砖'
ROOF='阶梯教室 · 卷材'

def opening(w,h,right,base,slice_,wide):
    # Local y=0 is the actual ceramic surface. The reveals around the
    # outer glazing are deep enough to shade the edges in the afternoon.
    left=-right
    top=h+base
    def panel(a,b,x,z):
        wall('瓷砖',a,0,b,0,x,z-x,cols=[.747+.032*x]*2+[.747+.032*z]*2)
    panel(-w,left,.775,CROWN)
    panel(right,w,.775,CROWN)
    if base>.785:panel(left,right,.775,base)
    panel(left,right,top,CROWN)
    dark=.639 if not wide else .748
    wall('窗',left,-.197,right,-.197,base,h,dark,uvrect(.248,.248,*slice_))
    for s in (-1,1):
        wall('阴缝',s*right,0,s*right,-.209,base,h,.921 if s<0 else 1.06)
        box(FRAME,s*(right-.039),-.159,base,.079,.081,h,.98,base=True)
        box('灰泥',s*(right+.022),-.097,base-.003,.051,.209,h+.007,.917,base=True)
    for v in [base,top]:
        box('檐口',0,-.095,v-.022,right*2.+.05,.221,.049,.942,base=True)
    for t in ((0,.744,1.) if wide else (0,.227,.491,.753,1.)):
        box(FRAME,0,-.137,base+t*h-.032,right*2,.088,.061,base=True)
    if wide:
        for s in (-1,1):box(FRAME,s*right*.376,-.141,base,.046,.087,h)
    else:
        box(FRAME,0,-.143,base,.027,.066,h)
        box('暗框',0,-.068,base+.491*h-.035,right*2,.134,.092,base=True)
    box('基石',0,.032,base-.061,right*2+.168,.235,.071,.822,base=True)
    box('勒脚',0,.122,base-.075,right*2+.144,.016,.015,.841)

def face_ring(sheet):
    h=CROWN
    for j in range(SECTORS):
        a=pi+j*DA;b=a+DA
        p=(RADIUS*cos(a),RADIUS*sin(a));q=(RADIUS*cos(b),RADIUS*sin(b))
        # Continuous coping, faceted in narrow intervals on the outside.
        face(ROOF,[(0,0,h),(*q,h),(*p,h)],[(0,0),(q[0]/13.964,-q[1]/13.964),(p[0]/13.964,-p[1]/13.964)],.911)
        for k,w,z,d,t in [('瓷砖',.643,h-.818,1.074,.981),('阴缝',.669,h+.254,.04,.782),
                          ('板岩',.699,h+.292,.063,.694),('磁白',.673,h-.844,.063,.989),
                          ('阴缝',.63,h-.876,.033,.783)]:
            lo,hi=RADIUS-w*.5,RADIUS+w*.5
            inner=(lo*cos(a),lo*sin(a)),(lo*cos(b),lo*sin(b))
            outer=(hi*cos(a),hi*sin(a)),(hi*cos(b),hi*sin(b))
            wall(k,*outer[1],*outer[0],z,d,t)
            wall(k,*inner[0],*inner[1],z,d,t*.837)
            ring(k,0,0,RADIUS,w,z+d,a,b,1,t)
            face(k,[(*outer[0],z),(*outer[1],z),(*inner[1],z),(*inner[0],z)],t=t*.91)
            if not j:wall(k,*outer[0],*inner[0],z,d,t)
            if j==SECTORS-1:wall(k,*inner[1],*outer[1],z,d,t)
        for k,scale,z,dh in [(PLINTH,1.0008,.123,.653),('勒脚',1.0014,.001,.124)]:
            wall(k,q[0]*scale,q[1]*scale,p[0]*scale,p[1]*scale,z,dh)
        beam('勒脚',p,q,.105,.759,.029)
        hitline(p,q,.119)
        wide=j in LARGE
        if not wide and (j-1 in LARGE or j+1 in LARGE):continue
        if wide:
            a-=DA;b+=DA
            p=(RADIUS*cos(a),RADIUS*sin(a));q=(RADIUS*cos(b),RADIUS*sin(b))
        if j not in SLITS and not wide:
            wall('瓷砖',*q,*p,.773,h-.773,cols=[.768,.768,.99,.99])
            continue
        with at((p[0]+q[0])*.5,(p[1]+q[1])*.5,0,(a+b)*.5-pi*.5):
            if wide:
                opening(dist(p,q)*.5,2.729,1.276,3.813,sheet[9+LARGE.index(j)],True)
            else:
                opening(dist(p,q)*.5,5.608,.414,.934,sheet[SLITS.index(j)],False)
    for j in (6,12,23,35):
        u=(j+.5)*DA+pi
        with at(cos(u)*RADIUS,sin(u)*RADIUS,0,u-pi*.5):
            wings.pipe(0,.169,6.693)
            box('阴缝',0,.144,.327,.237,.162,.164)

def membrane():
    r=RADIUS
    # Staggered laps in rolls of weatherproofing. Flat, mottled roof in the
    # aerial reference, instead of radial ribs above the auditorium.
    g=random.Random(761).uniform
    def edge(x):return -sqrt(max(0.,(r-.218)**2-x*x))
    x=-r+.23
    while x<-.02:
        x1=min(-.014,x+1.014)
        a=edge(x);b=edge(x1)
        y=a
        while y<-.021:
            lo=y
            hi=min(-.01,y+g(3.162,6.743));t=g(.811,1.054)
            if hi-lo>.021:
                z=CROWN+.012
                c=b if lo==a else lo
                face(ROOF,[(x,hi,z),(x1,hi,z),(x1,c,z),(x,lo,z)],
                     [(xx/13.964,-yy/13.964) for xx,yy in ((x,hi),(x1,hi),(x1,c),(x,lo))],t)
                line(ROOF,(x,lo),(x1,c),.058,z+.002,.655)
            y=hi
        line(ROOF,(x,a),(x,0),.076,CROWN+.015,.703)
        x=x1

def steps(width,top,count,run,landing):
    box('基石',0,landing/2,0,width,landing,top,.96,base=True)
    step(0,landing/2,width,landing+.019,top)
    for i in range(count):
        y=landing+(i+.5)*run;z=top-i*(top-.09)/count
        box('勒脚',0,y,0,width-.012,run+.004,z-.033,.916)
        box('基石',0,y+.007,z-.035,width,run+.013,.035,.986)
        for o in (.029,.072):box('板岩',0,y+run/2-o,z,width-.056,.011,.0018,.531)
        step(0,y,width,run+.019,z)
        for k in (-2,-1,0,1,2):
            box('阴缝',k*width/5.613,y,z,.008,run-.018,.0015,.681)
    length=landing+count*run
    for s in (-1,1):
        x=s*(width/2-.026)
        solid(x,length*.5,.164,length+.103,'rail')
        for i in range(count+2):
            if i<=1:y=.148+i*(landing-.148);z=top
            else:y=landing+run*(i-1.74);z=top-(i-2)*(top-.09)/count
            h=z+.946
            col('铝',x,y,z-.015,.024,.975,10)
            col('支架',x,y,z-.012,.058,.048,12)
            if i:
                for dz,w in [(0,.043),(-.379,.018),(-.693,.019)]:
                    tube('铝',add(last,(0,0,dz)),(x,y,h+dz),w,N=10,caps=True)
            last=(x,y,h)
    return length

def porch(west):
    # The two ends have different head heights and approaches. Left and
    # right here are in the local coordinates of the entrance.
    top=1.096 if west else .933
    width=6.826 if west else 5.792
    panel=width*.75
    roof=4.478 if west else 3.982
    depth=3.153 if west else 2.368
    for s in (-1,1):
        x=s*(panel*.5+.297)
        box('瓷砖',x,.146,0,.599,.49,roof+.219,grad=.826)
        box(PLINTH,x,.156,.09,.602,.501,.696)
        solid(x,.127,.613,.553)
        box('石灰',x,.116,roof-.437,.648,.561,.198,base=True)
        box('铝',x,.398,roof-.374,.592,.045,.048)
    door(0,.046,panel-.218,roof-top-.458,top,6 if west else 4)
    for i in (-1,1):
        with at(i*panel*.328,.206,top+.774):
            for side in (-1,1):
                x=side*.105
                for z in (0.,.527):tube('铝',(x,0,z),(x,.108,z),.015,N=8)
                tube('铝',(x,.108,0),(x,.108,.527),.019,N=9)
    box('暗框',0,.076,roof-.339,panel,.319,.291,base=True)
    box('檐口',0,.186,roof-.118,panel+.182,.378,.146,base=True)
    d=depth/2
    box('石灰',0,d-.021,roof,width+.31,depth+.227,.242,.924,base=True)
    box('瓷砖',0,depth+.052,roof-.017,width+.392,.227,1.619 if west else .929,base=True)
    box('磁白',0,depth+.181,roof-.03,width+.429,.066,.061,base=True)
    box('阴缝',0,depth+.043,roof+(1.608 if west else .911),width+.379,.28,.078,.737)
    box('防水层',0,d-.021,roof+.251,width+.16,depth-.12,.045)
    for s in (-1,1):
        box('瓷砖',s*(width/2+.059),d,roof,.238,depth+.143,1.563 if west else .911,base=True)
        box('铝',s*(width/2+.057),d,roof+(1.562 if west else .899),.247,depth+.114,.055)
        for off in (.38,.872):
            box('暗框',s*width*.237,depth*off,roof-.024,1.047,.262,.031,base=True)
            box('磁白',s*width*.237,depth*off,roof-.037,.992,.217,.024,base=True)
    length=steps(width,top,7 if west else 6,.379 if west else .357,1.371)
    if west:
        for s in (-1,1):place('外墙 · 空调室外机',-width*.5-.644,.017,1.146 if s==-1 else 1.998,0,1.146)
        for x in (-2.923,-.847,.839,2.94):
            box('支架',x,depth+.169,roof+1.146,.067,.083,.131)
    return length

def rear(glazing):
    """A short diagonal junction links the quadrant to the west end of A."""
    h=CROWN;r=RADIUS
    # Straight edges of the quarter circle. Keep the south eave uninterrupted
    # until the shallow link, where the actual roof steps out.
    wall('瓷砖',0,-r,0,-6.481,0,h)
    hitline((0,-r),(0,-6.481),.111)
    wall('瓷砖',-r,0,-7.806,0,.006,h)
    hitline((-r,0),(-7.801,0),.106)
    beam('勒脚',(-r,0),(-7.816,0),.096,.012,.424)
    with at(.012,0,0,-pi/2):
        for x in (8.279,11.77,15.271,18.884,22.253):
            glazing(x,0,3.866,1.281,2.48,'stair')
        for x in (7.154,16.499,23.426):wings.pipe(x,.14,h-.179)
    # Only a very short section of glazed rear wall shows in the aerials.
    for x in (-20.963,-17.972,-12.34,-9.552):
        glazing(x,0,1.325,1.46,4.124,'stair')
    for side in (-22.951,-8.144):wings.pipe(side,.143,h-.108)
    # North of the link the main curved roof runs right to the edge.
    # End flush against the west party wall of A, allowing only the
    # thickness of the flashing to cover the construction joint.
    join=(724.18-CENTRE[0])*S
    rim=[(0,-r),(0,-6.484),(2.889,-3.616),(join,-3.616),
         (join,3.196),(-7.883,3.196),(-7.883,0),(-r,0)]
    for a,b in zip(rim,rim[1:]):
        if a[0]!=b[0] and (a[1]==b[1] or a[1]==-6.484) and a[1]!=0:
            wall('瓷砖',*a,*b,.009,h,cols=(.77,.77,1,1))
            beam('勒脚',a,b,.083,.019,.41)
        if a[0]==b[0]!=0:wall('瓷砖',*a,*b,.007,h,cols=(.78,.78,1.,1.))
        if a[1]!=0 and (a[0]!=0 or b[0]!=0):hitline(a,b,.133)
        beam('板岩',a,b,.221,h-.014,.361,.73)
        beam('机座',a,b,.263,h+.335,.061,.772)
        beam('檐口',a,b,.223,h-.286,.15,.871,base=True)
    # Three non-overlapping roof regions and a narrow oblique closure.
    rect(ROOF,-7.883*.5,3.196*.5,7.883,3.196,h)
    rect(ROOF,join*.5,-.21,join,6.812,h)
    face(ROOF,[(0,-6.484,h),(0,-3.616,h),(2.889,-3.616,h)],t=.941)
    for x in seql(-7.59,join-.316,14):
        line(ROOF,(x,0 if x<0 else -3.56),(x,3.081),.028,h+.019,.708)
    with at(-.016,.014):
        for x in (-6.445,-3.432,-.419,2.594):glazing(x,3.185,1.417,1.548,4.126,'stair')
        for x in (-7.345,4.289):wings.pipe(x,3.334,h-.224)
    solid(-3.9415,1.598,7.888,3.196)
    solid(join*.5,-.21,join,6.812)
    for j in range(12):
        y=-6.484+2.868*(j+.5)/12;dx=2.889*(j+1)/12
        solid(dx*.5,y,dx+.002,2.868/12+.004)
    # The west portal lies under the curve. The lower portico projects
    # over the steps while the dark coping terminates above the right pier.
    box('瓷砖',-r+.649,-2.925,.024,1.452,7.106,h-.328,grad=.832)
    box('板岩',-r+.652,-2.927,h-.307,1.493,7.137,.118,.719)
    solid(-r+.64,-2.925,1.468,7.105)
    box('檐口',-r+.044,-2.941,h-.819,.704,7.018,1.081,base=True)
    box('板岩',-r+.044,-2.941,h+.258,.721,7.018,.092,.731)
    box('瓷砖',-r+.624,-.302,.123,1.25,1.671,.618)


def courts():
    # Paving and the end of the short entrance walk match the clearings
    # visible on the east side of the basketball courts.
    with at(-RADIUS-.161,-2.931,0,pi/2):
        solid(0,-.361,6.442,.798)
        length=porch(True)
        for i in range(7):
            y=length+.292+i*.588
            rect('铺地',0,y,8.607,.582,.058,.903+.093*sin(i*2.763))
            for s in (-1,1):rect('基石',s*4.348,y,.083,.575,.063,.843)
    with at(-3.877,-RADIUS-.044,0,pi):
        box('瓷砖',0,-.57,.06,6.824,1.145,6.347,grad=.779)
        box(PLINTH,0,-.564,.02,6.916,1.148,.757)
        solid(0,-.537,6.844,1.148)
        length=porch(False)
        for j in range(8):
            w=6.872+.087*j
            y=length+.223+.448*j
            box('路边',0,y,.014,w-.01,.448,.151,.934)
            rect('铺地',0,y,w,.4475,.169,.932+.069*cos(j*2.147))
            rect('板岩',0,y+.215,w,.009,.171,.774)
        # A narrower strip joins the diagonal footpath passing the flower bed.
        for j in range(3):
            rect('基石',(-.61+j)*1.224,length+3.593,1.194,.342,.177,.841)
        step(0,length+1.817,6.879,3.677,.169)
        box('路边',.467,length+3.589,.023,3.691,.347,.149)
    for i in range(2):
        for u,v,h in [(-1.831,1.419,CROWN+.026),(-19.904,-2.477,CROWN+.02)]:
            box('铝',u,v+(.273 if i else -.273),h,1.122,.214,.147,.706)


def creeper():
    # The lower part of the west arc has dark climbing growth. Interpolate
    # directly on each facet so fine stems do not stand off the corners.
    g=random.Random(21911).uniform
    length=2*RADIUS*sin(DA*.5)
    def point(u,z,offset):
        j=int(u/length)
        angle=pi+(j+.5)*DA
        along=u-(j+.5)*length
        r=RADIUS*cos(DA*.5)+offset
        return (r*cos(angle)-along*sin(angle),r*sin(angle)+along*cos(angle),z)
    def blade(p,u,size,az,tone,idx):
        a=pi+u/RADIUS
        side=(-sin(a),cos(a),0.)
        out=(cos(a),sin(a),0.)
        drop=add(mul(side,sin(az)),(0,0,-cos(az)))
        left=add(mul(side,cos(az)),(0,0,sin(az)))
        bend=g(.157,.733)
        twist=g(-.247,.246)
        def pt(x,y,t):
            e=add(mul(drop,x),mul(left,y))
            return add(p,mul(add(e,mul(out,x*bend+t+twist*y)),size))
        rib=pt(.369,0,.126)
        tip=pt(1.,.054,.069)
        key=('阶梯教室 · 老藤叶','阶梯教室 · 藤叶','阶梯教室 · 红梢')[idx]
        for s in (-1,1):
            a0=pt(.043,.265*s,.028);a1=pt(.363,.511*s,.038);a2=pt(.512,.296*s,.047)
            face(key,[p,a0,a1,rib],[(0,.5),(.037,.5+.238*s),(.367,.5+.49*s),(.356,.5)],tone*.872)
            face(key,[rib,a1,a2],[(.356,.5),(.367,.5+.49*s),(.518,.5+.292*s)],tone)
            face(key,[rib,a2,tip],[(.356,.5),(.518,.5+.292*s),(1.,.5)],tone*.961)
        if idx==2:
            face('阶梯教室 · 叶脉',[pt(.069,.01,.029),pt(.39,-.014,.128),pt(.39,.015,.129)],t=.946)
    with group('06  弧墙上攀援的春藤',ACA,*P(*CENTRE)):
        for patch,base in enumerate((2.28,3.81,5.73,7.14,8.34,9.441,10.49,11.27,12.68,13.77,
                14.618,15.511,16.49,17.363,18.617,20.18,22.78,25.11,26.37,28.113,30.419,31.814)):
            height=(.871+1.186*exp(-((base-13.217)/3.821)**2)+
                    .57*exp(-((base-26.472)/3.467)**2)+g(-.335,.308))
            cap=3.627 if patch in (7,12) else height
            for i in range(6):
                theta=g(0,tau)
                h=g(.446,1.09)*(cap if i<2 else height)
                u=base+g(-.426,.408)
                phase=g(-.19,.193)
                n=max(6,round(h/.094))
                q=point(u,.061,.039)
                for j in range(n):
                    t=(j+1)/n;z=.054+h*t
                    u+=phase*.286+.056*sin(theta+j*.817)
                    # Climb up either side of the window and avoid the panes.
                    if z>.859:
                        for col_ in SLITS:
                            center=(col_+.5)*length
                            if abs(u-center)<.456:
                                u=center+copysign(.456,u-center)
                    p=point(u,z,.041+.013*sin(j*1.748))
                    tube('细枝',q,p,.0086-.0068*t,.0079-.0065*t,4,.873)
                    q=p
                    for s in (-1,1):
                        if g(0,1)<.128:continue
                        u1=u+s*g(.059,.196)
                        z1=z+g(-.053,.123)
                        b=point(u1,z1,g(.073,.158))
                        tube('苔根',q,b,.0038,.0018,3,.812)
                        fresh=t>.724 and g(0.,1.)<.527
                        c=2 if fresh else int(g(.126,1.861))
                        blade(b,u1,g(.087,.18),g(.074,1.338)*s,g(.762,1.09),c)
        # The narrow strip catches the edge of the footpath at its west end.
        # Low clumps leave both stair landings open.
        for i in range(32):
            u=g(2.186,32.023)
            p=point(u,.099,g(.47,.931))
            place('花灌木'+str(i%2),*p,g(-.65,2.944),(g(.364,.773),g(.37,.714),g(.321,.772)))
