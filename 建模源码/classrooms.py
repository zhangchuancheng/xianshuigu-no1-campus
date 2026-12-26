"""B 区的圆角与窗列，C 区向操场敞开的凹形前庭。"""
from finishes import *
import wings

mat('白楼 · 背光砖','cbcac5','wall.jpg',3.617,.731,norm=.142)
mat('白楼 · 窗内灰','86898a','chalk.jpg',1.164,.851)
mat('白楼 · 压顶','dad7ce','grey_plaster.jpg',1.481,.839,norm=.164)
mat('白楼 · 标高线','b2a895','chalk.jpg',1.869,.727)
mat('白楼 · 砖灰','756b65','granite.jpg',1.786,.598,norm=.227)
mat('白楼 · 水磨石','c1bcb4','granite.jpg',1.724,.515,norm=.19)
NORTH=pi
WEST=pi*.5
EAST=-pi*.5
CORNICE='白楼 · 压顶'
STAIR='白楼 · 水磨石'
REVEAL='白楼 · 背光砖'
BAND='白楼 · 标高线'
SKIRT='白楼 · 砖灰'
H=15.372
PITCH=3.698
rnd=random.Random(384323)

def bay(x,width,style='class',first=0):
    # Geometry behind the front plane and a separate transom over the two
    # sashes. For the cylindrical end, there is a single, tall pane per bay.
    g=rnd.uniform
    eyelid=style=='narrow'
    tall=style=='stair'
    setback=.163 if eyelid else .146
    w=width*.5
    with at(x):
        for j in range(first,4):
            z=PITCH*j+(.897 if eyelid else .756 if tall else 1.031)
            h=2.113 if eyelid else 2.622 if tall else 1.982
            t=.61 if eyelid else .973
            edge=.032 if eyelid else .046
            for s in (-1,1):
                wall(REVEAL,w*s,0,w*s,-setback-.031,z,h,.911)
                box('窗框',s*(w-edge*.5),-setback+.044,z,edge,.07,h,t,base=True)
            box(REVEAL,0,-setback*.5,z+h-.032,width,setback+.058,.054,.888,base=True)
            box(CORNICE,0,-.04,z-.053,width+.067,.302,.058,.941,base=True)
            box(BAND,0,.077,z-.067,width+.056,.017,.019,.972)
            a,b=(rnd.randrange(4)*.25+.001 for _ in range(2))
            wall('窗',-w,-setback,w,-setback,z,h,g(.613,.857) if eyelid else g(.791,.966),uvrect(.248,.248,a,b))
            for f in ((0,.72,1.) if not tall else (0,.36,.724,1.)):
                box('窗框',0,-setback+.047,z+h*f-.026,width,.071,.048,t,base=True)
            n=1 if eyelid else max(2,round(width/.815))
            for m in range(1,n):
                xx=-w+width*m/n
                box('窗框',xx,-setback+.043,z,.041,.066,h,t,base=True)
            if not j and style in ('class','narrow'):
                n=max(3,round(width/.155))
                for i in range(1,n):
                    box('铝',-w+width*i/n,-.047,z+.041,.013,.023,h-.087,.784)
                box('支架',0,-.041,z+.882,width,.021,.024)
        def pier(a,b):
            wall('瓷砖',-w,0,w,0,a,b-a,cols=[.788+.014*a]*2+[.796+.013*b]*2)
        prev=.0
        for j in range(first,4):
            z=PITCH*j+(.897 if eyelid else .756 if tall else 1.031)
            pier(prev,z)
            prev=z+(2.113 if eyelid else 2.622 if tall else 1.982)
        pier(prev,H)

def strip(w,count,width,style='class',band=False,drain=False,first=0,air=()):
    half=w*.5
    pitch=w/count
    for i in range(count):
        x=(i+.5)*pitch-half
        if i in air:
            floor=1+(2*i)%3
            place('外墙 · 空调室外机',x+.447,.011,PITCH*floor+.193,0,.891)
        width1=min(width,pitch-.155)
        bay(x,width1,style,first)
        for a,b in [(x-pitch*.5,x-width1*.5),(x+width1*.5,x+pitch*.5)]:
            wall('瓷砖',a,0,b,0,0,H,cols=[.788,.788,.996,.996])
    trim(w,band,drain)

def trim(w,band=False,drain=False):
    box(SKIRT,0,.007,.038,w+.008,.047,.398)
    box(BAND,0,.027,.431,w+.018,.057,.048)
    if band:
        for j in range(1,4):
            z=PITCH*j
            box('阴缝',0,.073,z-.071,w+.162,.15,.048,.792,base=True)
            box(CORNICE,0,.052,z-.035,w+.226,.167,.177,base=True)
            box('磁白',0,.077,z+.135,w+.229,.174,.044)
        box(CORNICE,0,.073,H-.531,w+.247,.204,.163,base=True)
    box(CORNICE,0,.021,H-.049,w+.217,.221,.144,base=True)
    box('瓷砖',0,-.051,H+.082,w+.097,.246,.249)
    box('石灰',0,-.021,H+.326,w+.19,.311,.084,base=True)
    if drain and w>1.85:
        for s in (-1,1):wings.pipe((w*.5-.297)*s,.191,H+.289)

def flank(x1,y1,x2,y2,az,count=0,width=1.69,band=True,drain=False,style='class',air=()):
    with at(*P((x1+x2)*.5,(y1+y2)*.5),az):
        w=hypot(x1-x2,y1-y2)*S
        if count:strip(w,count,width,style,band,drain,air=air)
        else:
            wall('瓷砖',-w*.5,0,w*.5,0,0,H,cols=[.747,.747,1.,1.])
            trim(w,band,drain)

def roof(x1,y1,x2,y2):
    # Solid footprints keep map landings outside the recessed rooms.
    w,d=(x2-x1)*S,(y2-y1)*S
    with at(*P((x1+x2)*.5,(y1+y2)*.5)):
        solid(0,0,w+.004,d+.004)
        rect('屋面沥青',0,0,w+.005,d+.005,H,.93)
        for t in seql(.073,.927,max(2,round(w/1.262))):
            rect('防水层',w*(t-.5),0,.033,d-.076,H+.002,.782)
        # Deep dark inner walls provide a back to each bank of windows.
        box('白楼 · 窗内灰',0,0,.069,w-.594,d-.594,H-.087,.516)

def landing(w,z,n,depth,step_size=.344):
    box('路边',0,depth*.5,.013,w,depth,z-.029,.819)
    box(STAIR,0,depth*.5,z-.036,w+.069,depth+.011,.038)
    step(0,depth*.5,w,depth+.022,z+.002)
    end=depth+n*step_size
    for i in range(n):
        d=depth+(i+.5)*step_size
        h=z-i*(z-.052)/n
        box(SKIRT,0,d,.01,w-.021,step_size+.003,h-.035,.914)
        box(STAIR,0,d+.004,h-.039,w+.013,step_size+.012,.039)
        step(0,d,w+.012,step_size+.023,h)
        for x in (-.063,-.036):
            rect('勒脚',0,d+.5*step_size+x,w-.11,.014,h+.002,.631)
    for s in (-1,1):
        x=(w/2-.061)*s
        pts=[]
        for j in range(n+2):
            if j<2:h=z;d=.093 if j==0 else depth
            else:
                h=z-(j-2)*(z-.052)/n
                d=depth+(j-1.173)*step_size
            col('支架',x,d,h-.009,.031,.964,10)
            col('铝',x,d,h-.002,.065,.057,12)
            pts.append((x,d,h+.941))
        for dh in (.0,-.344,-.653):
            for p,q in zip(pts,pts[1:]):
                tube('铝',add(p,(0,0,dh)),add(q,(0,0,dh)),.037 if not dh else .014,N=9,caps=True)
        solid(x,end/2,.131,end+.014,'rail')

def entrance(w,letter):
    is_c=letter=='C'
    level=.599 if is_c else .453
    z=3.573
    door(0,.034,4.588,z-level-.229,level,4)
    for s in (-1,1):
        u=s*2.623
        box('瓷砖',u,.114,.031,.493,.583,z-.012,grad=.757)
        box(SKIRT,u,.129,.026,.519,.599,level+.257)
        box('磁白',u,.128,z-.26,.566,.616,.163,base=True)
        solid(u,.164,.513,.594)
        for height in (.852,1.436):
            tube('铝',(s*1.17,.169,level+height),(s*1.17,.331,level+height),.02,N=8)
        tube('铝',(s*1.17,.33,level+.852),(s*1.17,.33,level+1.436),.021,N=8)
    depth=2.558 if is_c else 2.296
    box('石灰',0,depth*.5,z,6.472,depth,.232,.968,base=True)
    box('瓷砖',0,depth-.061,z-.035,6.557,.187,.643,base=True)
    box('板岩',0,depth-.057,z+.605,6.594,.221,.036,.862)
    box('屋面沥青',0,depth*.5,z+.235,6.245,depth-.384,.014,.836)
    for s in (-1,1):
        box('磁白',s*1.479,1.277,z-.053,.927,.272,.063,base=True)
        box('瓷砖',s*3.156,depth*.5,z,.159,depth,.604,base=True)
    sign('教学楼'+letter+'区',2.849,.431,0,depth+.054,z+.082,'dark')
    strip(w,3,2.084 if is_c else 1.721,'stair',is_c,False,first=1)
    landing(min(w-.36,7.227),level,4 if is_c else 3,1.489)

def west_campus():
    # The dark notch in the roof plan faces the running track. The two
    # forward wings each carry five narrow windows on every level.
    global rnd
    rnd=random.Random(8169)
    west,left,right,east=235.17,267.882,294.178,326.89
    front,inside,rear=717.914,728.705,747.542
    with assembly('03'),group(label(3),ACA):
        for i,(x1,x2) in enumerate([(west,left),(right,east)]):
            roof(x1,front,x2,rear)
            flank(x1,front,x2,front,NORTH,5,1.606,True,False,'hall')
            flank(x1,rear,x2,rear,0,5,1.964,True,True,'class',(1,4) if i else (0,1))
            xx=x2 if not i else x1
            # The inward-facing walls of the recess are blank in the drone view.
            flank(xx,front,xx,inside,EAST if not i else WEST)
            xx=x1 if not i else x2
            flank(xx,front,xx,rear,WEST if not i else EAST,0,band=True,drain=True)
            wings.ventilator(*P(x1+.53*(x2-x1),front+8.1,H+.012),.783)
            with at(*P((x1+x2)*.5,front)):
                for s in (-1,1):
                    col('支架',s*4.097,-.473,.049,.114,.043,10)
        roof(left,inside,right,rear)
        flank(left,rear,right,rear,0,4,1.76,True,False,'stair')
        with at(*P(281.03,inside),NORTH):
            entrance((right-left)*S,'C')
            for s in (-1,1):
                wings.pipe(s*(right-left)*.5*S-s*.366,.191,H+.24)
        with at(*P(281.03,inside)):
            w=(right-left)*S
            for i in range(9):
                rect('铺地',0,-.573*(i+.5),w-.002,.571,.103,.919+.036*cos(i*.941))
            rect(SKIRT,0,-5.135,w-.034,.082,.107,.78)
            step(0,-2.614,w-.035,5.243,.104)
        for i in range(2):
            col('铝',X(278.26+5.133*i),Y(742.27),H+.013,.089,.62,10)
    with assembly('03'),group('03  操场南端 · 教学前庭',PATH):
        # Stone edging follows the two inner wings. The central opening
        # lines up with the approach between the two planting beds.
        for x1,x2 in [(west,left),(right,east)]:
            flat('基石',x1,front-2.1,x2,front,.053,.861)
            for j in range(12):
                x=mix(x1,x2,(j+.5)/12)
                rect(BAND,X(x),Y(front-1.055),.011,2.06*S,.054,.784)
        for s in (-1,1):
            with at(*P(281.03+s*10.413,inside-4.67)):
                box('路边',0,0,.051,.826,2.286,.397,.874)
                box('石灰',0,0,.433,.924,2.378,.087)
                box('勒脚',0,0,.514,.769,2.211,.026,.526)
                for j in (-1,0,1):
                    place('花灌木0',0,j*.669,.521,j*1.179,(.344,.44,.452))
                solid(0,0,.932,2.395,'planter')


def quadrant(u,v,r):
    # The southern portion of the west wall is straight. A quarter turn,
    # rather than a whole semicircle, leaves room for the two large windows.
    x,y=P(u,v)[:2]
    with at(x,y):
        n=11
        for i in range(n):
            a=pi+(pi/2)*i/n;b=pi+(pi/2)*(i+1)/n
            p=(r*cos(a),r*sin(a));q=(r*cos(b),r*sin(b))
            l=dist(p,q)
            face('屋面沥青',[(0.,0.,H),(*q,H),(*p,H)],[(0,0),(q[0]/3,q[1]/3),(p[0]/3,p[1]/3)])
            wall('白楼 · 窗内灰',q[0]*.947,q[1]*.947,p[0]*.947,p[1]*.947,0,H,.689)
            hitline(p,q,.118)
            with at((p[0]+q[0])*.5,(p[1]+q[1])*.5,0,(a+b)*.5-pi*.5):
                strip(l,1,.559,'narrow')
        # Close the circular stairwell to map picks just behind the facade.
        for i in range(48):
            d=(i+.5)*r/48
            h=sqrt(max(.001,(r-.023)**2-d*d))
            solid(-d,-h*.5,r/48+.014,h)
            solid(-h*.5,-d,h,r/48+.014)

def south_cover():
    """Low, striped strip behind B on the aerials. An open canopy is tentative."""
    u0,u1=793.86,906.92
    front,back=776.56,790.52
    w=(u1-u0)*S;half=(back-front)*S/2
    with assembly('S8'),group('B 区 · 楼后浅色棚（形制推测）',ACA,*P((u0+u1)/2,(front+back)/2)):
        rect('混凝土',0,0,w+.459,2*half+.268,.026,.895)
        for t in (-1,1):
            y=t*(half-.434)
            box('支架',0,y,2.526,w,.17,.223)
            box('铝',0,t*half,2.634,w+.103,.116,.153)
            for x in seql(.433-w*.5,w*.5-.433,15):
                box('基石',x,y,.028,.302,.291,.21)
                box('支架',x,y,.219,.123,.123,2.435)
                solid(x,y,.233,.233,'post')
                tube('铝',(x,y,2.073),(x,y-t*.659,2.737),.033,N=6)
                tube('铝',(x,t*half,2.687),(x,0,3.173),.062,N=6)
        for i in range(56):
            l=w*(i/56-.5);r=l+w/56
            tone=.925+.049*cos(i*2.345)
            if i>11 and i%7 in (0,1):tone*=.892
            for t in (-1,1):
                face('梯厅 · 拱顶',[(l,0,3.198),(l,t*half,2.702),(r,t*half,2.702),(r,0,3.198)],t=tone)
                tube('梯厅 · 拱肋',(l,0,3.212),(l,t*half,2.716),.023,N=5)
        box('铝',0,0,3.164,w+.179,.192,.069)

def south_campus():
    global rnd
    rnd=random.Random(9274)
    west=792.914
    front=746.364
    radius=7.446
    u=west+radius/S;v=front+radius/S
    back=773.31
    start,porch,end=818.086,834.795,909.418
    face_y=753.881
    door_u=.5*(start+porch)
    with assembly('02'),group('02  B 区 · 弧窗与楼梯间',ACA):
        quadrant(u,v,radius)
        roof(west,v,u,back)
        roof(u,front,start,back)
        flank(west,v,west,back,WEST,2,1.876,False)
        flank(u,front,start,front,NORTH,2,1.757,False)
        flank(west,back,start,back,0,4,1.851,False,True)
        with at(*P(west,back-.322),WEST):
            wings.pipe(0,.142,H+.312)
        # A run of light paving can be seen below the windows from the statue.
        for j in range(19):
            a=pi+j*pi/38;b=a+pi/38
            with at(*P(u,v)):
                ring('基石',0,0,radius+.698,1.386,.067,a,b,2,.962)
                line('阴缝',((radius+.176)*cos(a),(radius+.176)*sin(a)),
                            ((radius+1.306)*cos(a),(radius+1.306)*sin(a)),.012,.069)
        flat('基石',west-2.889,v,west,back,.068,.936)
    with assembly('02'),group(label(2),ACA):
        roof(start,front,porch,back)
        roof(porch,face_y,end,back)
        flank(start,back,end,back,0,12,2.52,False,True,'class',(2,5,7,10))
        flank(porch,front,porch,face_y,EAST,1,1.359,False,False,'stair')
        # The last three bays meet the three-storey shoulder of 10. Below
        # the fourth floor the connector hides this section of the wall.
        seam=883.65
        flank(porch,face_y,seam,face_y,NORTH,7,2.293,False,True,'class',(2,6))
        with at(*P((seam+end)*.5,face_y),NORTH):
            strip((end-seam)*S,3,2.39,'class',False,False,first=3)
        with at(*P(door_u,front),NORTH):entrance((porch-start)*S,'B')
        for x1,y1 in [(845.779,756.86),(866.41,769.91),(896.42,758.66)]:
            wings.ventilator(*P(x1,y1,H+.004),.728)
        for u0 in (856.34,875.68):
            with at(*P(u0,face_y),NORTH):wings.pipe(0,.124,H+.327)
        for j in range(76):
            x=mix(porch,seam,(j+.5)/76)
            rect('基石',X(x),Y(face_y-1.854),(seam-porch)*S/76-.006,1.756,.053,.914+.044*cos(j*2.19))
        # Entry walk and landing between the round end and the east classrooms.
        with at(*P(door_u,front)):
            for i in range(16):
                rect('铺地',0,-.482*(i+.5),7.712,.482,.066,.875+.055*sin(i*1.689))
            rect('基石',0,-7.671,7.841,.153,.068,.891)
    from school import glazing
    import end_towers
    with assembly('02'):
        end_towers.pavilion(2,end,926.684,763.793,19.886,4,glazing)
    south_cover()

    # Green border at the foot of the curved wing, with an opening along
    # the main path. The plant spacing, like the door header, is provisional.
    with assembly('02'),group('02  B 区 · 前窗下的绿篱',GREEN):
        g=random.Random(2881).uniform
        for x0,x1,y,d in [(802.166,817.196,742.686,1.167),(837.224,864.115,748.997,1.217),
                          (867.696,879.773,748.997,.932)]:
            span=(x1-x0)*S;n=round(span/.886)
            with at(*P((x0+x1)*.5,y)):
                box('路边',0,0,.018,span+.153,d+.122,.149)
                rect('勒脚',0,0,span-.044,d-.104,.17,.508)
                solid(0,0,span,d,'hedge')
                for i in range(n):
                    x=span*((i+.5)/n-.5)
                    place('绿篱段'+str(i%3),x,0,.142,0,(span/n+.026,d/.91,g(.542,.634)),(.93,.872,.706))
                for i in range(n+1):
                    x=span*(i/n-.5)
                    rect('阴缝',x,0,.015,d+.13,.169,.56)
        for i in range(13):
            a=pi*1.18+i*pi*.313/12
            d=radius+g(1.521,1.767)
            place('花灌木'+str(i%2),X(u)+d*cos(a),Y(v)+d*sin(a),.041,a,
                  (g(.451,.613),g(.51,.722),g(.348,.601)))
        with at(*P(826.476,729.41)):
            box('板岩',0,0,.053,6.58,.194,.013,.62)
            for i in range(56):box('支架',i*.1159-3.184,0,.067,.054,.141,.009,.721)
