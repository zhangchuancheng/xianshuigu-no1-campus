"""三道溢流口。薄水帘、断成股的落水、入池飞沫各用独立网格。"""
from finishes import *

mat('薄水帘','8da8ae',rough=.179,metal=.074,kind='spray')
mat('涧流','aec4ca',rough=.207,metal=.065,kind='spray')
mat('迸溅','eff8ff',rough=.139,kind='spray')
mat('跌水湿壁','758181','rock_face_03.jpg',1.29,.37,norm=.619)
mat('跌水暗层','45514f','rock_boulder_dry.jpg',1.08,.53,norm=.376)
mat('石边苔衣','749044','grass_path_2.jpg',.743,.956,norm=.664,kind='bloom')
GRAVITY=9.81

def splash(x,y,z,rd,idx):
    g=rd.uniform
    phase=g(.003,.997)
    speed=g(.267,1.227)+g(0,1.193)*g(.234,1.09)
    az=rd.randrange(1,32)
    # Each droplet is frozen at one sample of the same ballistic curve
    # that the web view follows, t in seconds, position in metres.
    life=2*speed/GRAVITY
    time=life*phase
    angle=az*.175-2.8
    p=(x+time*.821*cos(angle),y+time*.821*sin(angle),z+time*(speed-.5*GRAVITY*time))
    rad=g(.0026,.0099)
    ts=[add(p,(rad*cos(j*pi/2),rad*sin(j*pi/2),0.)) for j in range(4)]
    seed=[(phase+az,speed)]*3
    for s in (-1,1):
        tip=add(p,(0,0,s*rad*(1.+2.*abs(2*phase-1))))
        for j in range(4):
            a,b=ts[j],ts[(j+s)%4]
            face('迸溅',[a,tip,b],seed,t=g(.836,1.116))

def break_up(x,z,floor,width,index):
    rd=random.Random(9871+71*index)
    g=rd.uniform
    height=z-floor
    duration=sqrt(2*height/GRAVITY)
    # A varying flux leaves patches of exposed stone between the heavier
    # tongues of water. Cosine ridges line up at the lip and grow farther apart.
    def flow(y):
        return max(.0,min(1.,.525+.254*sin(7.8*y+index)+.196*cos(19.77*y-index*1.713)
                                        +.171*sin(y*31.6+index*2.713)+.11*sin(y*43.2)))
    def path(y,t,v,offset,phase):
        sec=t*duration
        px=x+.039+.026*sin(y*13.7+index)+v*sec+.017*sin(38*t+phase)*t
        py=y+offset*t+.023*sin(y*13.19+phase*.21+t*10.96)*t*t+.008*cos(t*39.7+phase)*t
        pz=z+.012-(height+.018)*t*t+.0047*sin(y*44.61+phase+t*10.63)
        return (px,py,pz)
    strips=47
    previous=[]
    for j in range(strips+1):
        y=mix(-width/2,width/2,j/strips)
        gain=flow(y)
        v=.816+gain*.235+.097*cos(13.2*y+index)
        drift=y*.076+.022*sin(y*9.011)
        row=[path(y,t,v,drift,y*8.94) for t in seql(0.,1.,16)]
        if j:
            for k,(a,b,c,d) in enumerate(zip(previous,row,row[1:],previous[1:])):
                t=k/15.
                if k>1 and t>.079+gain*(.82-.181*index)+g(-.111,.17):continue
                shade=g(.704,.972)*(.809+.318*gain)
                face('薄水帘',[a,b,c,d],[(y,t),(y+.04,t),(y+.04,t+.07),(y,t+.07)],shade)
        previous=row
    # Small rivulets start in coherent groups, not at a constant spacing.
    for j in range(23+index*4):
        y0=(mix(-.49,.49,(j+g(-.21,.29))/(22+index*4)))*width
        amount=flow(y0)
        v=.741+.492*amount+g(-.077,.178)
        spread=y0*.053+g(-.064,.084)
        for i in range(1+round(amount*3.26)):
            y=y0+g(-.044,.041)
            velocity=v+g(-.093,.113)
            drift=spread+g(-.046,.033)
            phase=g(-pi,pi)
            radius=g(.0027,.0137)*(.639+.381*amount)
            start=0 if not i else g(.002,.241)
            fade=g(.163,.422)+.427*amount
            last=None
            for k in range(27):
                t=mix(start,1.,k/26.)
                p=path(y,t,velocity,drift,phase)
                w=radius*(1.372-.794*t+.223*sin(36*t+phase+i)+g(-.293,.225))
                if last:
                    if t<fade or g(0.,1.)<.312:
                        if i%2 or radius<.008:
                            offset=(.407*w,w,0)
                            edge=(.29*w0,w0,0)
                            face('涧流',[sub(last,edge),add(last,edge),add(p,offset),sub(p,offset)],
                                 t=g(.629,1.121))
                        else:
                            tube('涧流',last,p,w0,w,4,g(.692,1.073))
                    if (t>.374 or index>0) and g(0,1)<.258*amount:
                        side=add(p,(g(.003,.047),g(-.066,.081),g(-.035,.025)))
                        tail=add(side,(g(-.012,.008),g(-.009,.011),g(.012,.054)))
                        tube('水花',side,tail,g(.003,.009),.0017,3,g(.796,1.))
                w0=w;last=p
            if i>1 and g(0.,1.)<.372:continue
            px,py=p[:2]
            for t in range(2+index):
                radius=g(.007,.054)*(.436+.803*amount)
                u=px+g(-.063,.145);v1=py+g(-.077,.094)
                oval('水花',u,v1,floor+radius*.578,radius*1.6,radius*1.413,radius,g(.744,1.05),5,3)
            for t in range(2+int(amount*6)+2*index):
                splash(px+g(-.041,.115),py+g(-.049,.048),floor+.002,rd,index)
        if index==2 and j%6==0:
            for r0 in (.174,.371,.619):
                a=g(-2.11,-.3)
                ring('倒影',px,py,r0,.013,.209,a,a+g(1.863,3.134),16)

def tendrils():
    rd=random.Random(7621)
    g=rd.uniform
    # The sunny, wet stone left of the first spillway carries a clump of
    # golden green groundcover. New shoots trail down towards the splash.
    for x,y,z,size in [(1.255,1.739,3.011,.861),(1.817,1.397,2.217,.42),(.418,-.944,4.281,.518),
                       (1.998,-2.132,1.827,.663),(.926,2.138,1.291,.548),(-.326,-1.36,4.361,.561)]:
        for i in range(13):
            a=2.399*i;l=size*g(.147,.57)
            p=x+l*cos(a),y+l*sin(a),z+g(.002,.079)
            r0=size*g(.109,.311)
            oval('石边苔衣',*p,r0*1.12,r0*.914,.116*size,g(.73,1.123),9,4)
            for j in range(3):
                angle=a+g(-.488,.59)
                reach=size*g(.324,.736)
                length=size*g(.276,1.14)
                last=p
                for m in range(9):
                    t=(m+1)/9.
                    u=reach*(1.-exp(-t*3.17))
                    q=(p[0]+u*cos(angle),p[1]+u*sin(angle),p[2]+.688*size*t*(1.-t)-length*t*t)
                    tube('嫩叶',last,q,.006,.00356,3,.747)
                    for s in (-1,1):
                        az=angle+s*g(.391,1.247)
                        l0=g(.045,.131)
                        with at(*q,az):
                            height=mix(.037,-.069,t)
                            face('叶背' if i%2 else '嫩叶',[(0,0,0),(l0*.44,-.029,height*.517),
                                 (l0,0,height),(l0*.49,.029,height*.528)],[(0,.5),(.48,0),(1,.5),(.51,1)],g(.746,1.116))
                    last=q


mat('塘边草 · 正面','667e34','veins.jpg',.719,.649,kind='bloom')
mat('塘边草 · 背面','99ad4f','veins.jpg',.719,.571,kind='bloom')
mat('青枝 · 阴面','476534','veins.jpg',.417,.687,kind='bloom')
mat('青枝 · 晴面','6a9043','veins.jpg',.417,.414,kind='bloom')

def rushes(g,s):
    # Fold each blade in two along its rib, with a slightly twisted tip.
    for i in range(93):
        a=i*2.397+g(-.34,.41)
        ratio=sqrt((i+.51)/93)
        radius=s*ratio*g(.086,.177)
        reach=s*ratio*g(.119,.529)
        height=s*g(.381,.727)
        roll=g(-1.33,1.318)
        sag=g(.416,.925)*ratio
        w=s*g(.0031,.0114)
        tone=g(.782,1.246)
        for j in range(6):
            t=j/5
            r=radius+reach*t*(.323+.677*t)
            angle=a+roll*(.21*t)
            c=(r*cos(angle),r*sin(angle),height*t*(1.-sag*t*t*.782))
            az=a+t*roll
            width=w*sqrt(1.-t*t)
            offset=(width*sin(az),-width*cos(az),width*roll*.316)
            mid=add(c,(-width*cos(az)*.421,-width*sin(az)*.421,width*.208))
            strip=[add(c,offset),mid,sub(c,offset)]
            if j:
                for k in range(2):
                    verts=[prev[k],prev[k+1],strip[k+1],strip[k]]
                    uv=[(k*.49,t-.2),((k+1)*.49,t-.2),((k+1)*.49,t),(k*.49,t)]
                    if j==5:verts.pop();uv.pop()
                    face('塘边草 · 背面' if i%6==0 else '塘边草 · 正面',verts,uv,
                         tone*(.549+.468*t)*(.819 if k==0 else 1.))
            prev=strip

def green_branch(g):
    # Dark sprays dip over the water at the edge of the stone path. Near
    # the path both sides of a leaf can be seen, so each is folded in 3D.
    def dip(a,b,t):
        return (cos(a)*t,sin(a)*t,b)
    for i in range(17):
        a=pi+g(-1.291,1.278)
        height=g(.796,1.453)
        reach=g(.464,.927)
        root=(g(-.09,.063),g(-.152,.15),-.037)
        def shoot(t):
            return add(root,dip(a,height*(1.-(t*1.349-1.)**2),reach*t**1.582))
        for j in range(10):
            base=shoot(j/10);tip=shoot((j+1)/10)
            tube('细枝',base,tip,.0102-.00086*j,.0094-.00086*j,6)
            if j<3:continue
            b=a+(-1)**j*g(.441,1.445)
            inc=g(.095,.358)-.29*(j/9)**2
            length=g(.187,.496)
            def twig(t):return add(tip,dip(b,inc*t-.22*t*t,length*t))
            for m in range(5):
                p=twig(m/5);q=twig((m+1)/5)
                tube('细枝',p,q,.0037,.0024,3)
                for side in (-1,1):
                    ang=b+side*g(.572,1.313)
                    l=g(.065,.132)
                    slope=g(-.39,.487)+inc-.51*(m/5)**2
                    bend=g(.086,.271)
                    twist=g(-.61,.558)
                    light=g(.762,1.121)
                    key='青枝 · 晴面' if i%3==0 or j>7 else '青枝 · 阴面'
                    def leaf(t,s):
                        return add(q,add(dip(ang,l*(slope*t+bend*sin(pi*t)),l*t),
                                   dip(ang+pi/2,l*.273*abs(s)*(-.171+twist*s),l*s*.273)))
                    for k in (-1,1):
                        mid=leaf(.482,0);point=leaf(1.,0)
                        a0=leaf(.163,k*.673);a1=leaf(.358,k);a2=leaf(.609,k*.884);a3=leaf(.807,k*.462)
                        t0=(.163,.5+k*.329);t1=(.358,.5+k*.497);t2=(.609,.5+k*.439);t3=(.807,.5+k*.231)
                        tm=(.482,.5)
                        face(key,[q,a0,a1,mid],[(0,.5),t0,t1,tm],light*.86)
                        face(key,[mid,a1,a2,a3],[tm,t1,t2,t3],light)
                        face(key,[mid,a3,point],[tm,t3,(1.,.5)],light*1.082)

def margin(slab):
    import lotus
    rnd=random.Random(54381)
    g=rnd.uniform
    with group('南院 · 新荷与岸草',GREEN):
        # Raised, half-unfurled blades beside the small white bridge.
        for u,v,n,spread,maxh in [(769.931,699.855,24,.237,.654),(787.084,700.147,18,.224,.438),
                                 (790.664,697.362,8,.191,.237),(766.76,698.945,13,.177,.44)]:
            for j in range(n):
                a=j*2.401+g(-.1,.11);l=sqrt(j)*spread
                h=max(.014,g(-.253,1.)*maxh)
                rad=g(.111,.251)*(.87 if h<.08 else 1.)
                lotus.leaf(rnd,X(u)+l*cos(a),Y(v)+l*sin(a)*.597,rad,h,g(0,tau),
                           g(-.742,.518)*min(1.,h*3.87),h>.24 and j%5==2)
        for u,v,z,rx,ry,height,a in [(791.701,697.482,.121,.602,.364,.574,1.138),
                                     (792.393,696.644,.097,.571,.381,.356,.679),
                                     (792.275,695.938,.118,.44,.419,.604,.297),
                                     (791.641,698.681,.131,.54,.524,.306,-.563),
                                     (792.206,694.29,.136,.51,.372,.317,-.278)]:
            with at(*P(u,v),a):
                slab(0,0,z,rx,ry,height,.0,'叠石暖灰',.962,12,4)
                solid(0,0,rx*1.436,ry*1.359,'rock')
        for u,v,z,s in [(793.137,696.462,.263,1.346),(792.71,697.149,.276,1.239),
                       (792.874,695.856,.261,1.313),(793.638,695.687,.149,.962),
                       (793.328,695.106,.217,1.172),(791.975,699.066,.181,.887),(792.38,696.683,.433,1.089)]:
            with at(*P(u,v,z)):rushes(g,s)
        with at(*P(792.619,693.232,.167)):green_branch(g)
