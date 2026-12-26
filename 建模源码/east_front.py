"""东侧三层配楼。四段沿街檐线共面，内院一侧的进深和楼梯分别定位。"""
from finishes import *
import porches, wings

# Roof lines on the rectified plan. Shared edges lie on one wall thickness
# near the opening rather than halfway across the public walk.
EAST=915.34
COURTS={
    # western wall, north end, south end, side of the taller connecting bay
    7:(898.52,418.51,473.31,-1),
    8:(898.51,509.42,564.18, 1),
    9:(879.34,598.89,653.68,-1),
    10:(879.51,690.61,745.43,1),
}
# The front opening of each arch is aligned with the columns on each side.
NORTH=(906.94,491.365)
SOUTH=(903.91,672.145)
# Rustication and small granite plinths use separate scales at eye level.
mat('柱面仿石','f0f0eb','chalk.jpg',2.764,.66,norm=.15)
mat('檐板暗边','5b5b58','grey_plaster.jpg',3,.804,norm=.14)
mat('外墙竖缝','bcb9ae','chalk.jpg',1.672,.773)
mat('楼脚拉毛','99958d','granite.jpg',2.411,.788,norm=.26)

def roof_rail(w,y,z,n):
    # Open square parapet returns: the sky remains visible between posts.
    box('檐板暗边',0,y,z,w+.047,.694,.106,base=True)
    box('磁白',0,y,z+.098,w+.047,.556,.084,base=True)
    for x in seql(-w*.5+.092,w*.5-.092,n+1):
        box('柱面仿石',x,y,z+.178,.183,.285,.578)
        box('檐口',x,y+.037,z+.182,.287,.333,.085,base=True)
    box('柱面仿石',0,y,z+.746,w+.062,.327,.203,base=True)
    box('檐口',0,y,z+.948,w+.086,.378,.051,base=True)

def pilaster(x,z=11.636,wide=False):
    w=1.104 if wide else .925
    box('柱面仿石',x,.226,.186,w,.553,z-.529,grad=.858)
    for side in (-1,1):
        box('磁白',x+side*(w*.5-.049),.492,3.997,.087,.048,z-4.647,base=True)
    # Three bands below the first-storey string course and an oversailing
    # capital with successively deeper drip mouldings.
    for h,dh,dx,dy,k in [(.034,.322,.16,.75,'楼脚拉毛'),(.349,.143,.13,.693,'檐口'),
                         (3.428,.118,.091,.632,'磁白'),(3.549,.21,.211,.741,'檐口'),
                         (3.917,.196,.126,.684,'檐口'),(4.109,.119,.042,.613,'柱面仿石'),
                         (z-1.18,.097,.068,.61,'檐口'),(z-1.089,.084,.137,.649,'磁白'),
                         (z-1.003,.167,.176,.696,'灰泥'),(z-.832,.211,.313,.825,'檐口'),
                         (z-.623,.104,.433,.913,'柱面仿石'),(z-.537,.211,.523,.947,'檐口')]:
        box(k,x,.22,h,w+dx,dy,dh,base=True)
    for h in (.812,1.224,1.636,2.048,2.46,2.872,3.284):
        box('外墙竖缝',x,.228,h,w+.015,.563,.015)

def moulding(w,z):
    for h,d,thick,k in [(3.535,.633,.18,'灰泥'),(3.712,.883,.152,'檐口'),
                         (3.859,.742,.064,'磁白'),(z-.391,.704,.138,'灰泥'),
                         (z-.248,.831,.092,'檐口'),(z-.157,.926,.186,'柱面仿石'),
                         (z+.031,1.026,.111,'檐口'),(z+.141,1.064,.084,'磁白')]:
        box(k,0,.286,h,w+.074,d,thick,base=True)
    for x in seql(-.5*w+.134,.5*w-.134,max(3,round(w/.258))):
        box('灰泥',x,.451,z-.524,.097,.259,.149,base=True)

def fan_lintel(x,y,z,w):
    # A shallow, filled triangular hood sits directly above each top sash.
    with at(x,y,z):
        h=.396;a=w*.5+.216
        face('柱面仿石',[(-a,.125,0),(a,.125,0),(0,.125,h)])
        box('檐板暗边',0,.101,-.006,2*a+.023,.187,.065,base=True)
        box('檐口',0,.088,.029,2*a+.169,.232,.081,base=True)
        for s in (-1,1):
            # Flat glazing bar and a cap with a projecting lower shadow.
            pts=[(0,.146,h),(a*s,.146,0),(a*s,.146,.124),(0,.146,h+.124)]
            face('灰泥',pts)
            face('檐口',[(0,-.054,h+.124),(0,.146,h+.124),(a*s,.146,.124),(a*s,-.054,.124)])
            tube('檐口',(0,.174,h+.105),(s*(a+.068),.174,.098),.046,N=6)
            tube('檐板暗边',(0,.160,h-.01),(s*a,.160,.006),.029,N=5,t=.876)
            box('柱面仿石',s*(a-.087),.089,-.114,.121,.194,.144,base=True)

def sash(glazing,x,floor,cap=False,unit=False,bright=.957):
    y=.011
    z=(.952,4.522,8.255)[floor]
    w=1.843 if floor!=1 else 1.901
    h=(2.111,2.144,2.067)[floor]
    glazing(x,y,z,w,h,'eu_plain',False,bright)
    for s in (-1,1):
        box('柱面仿石',x+s*(w*.5+.124),.084,z-.099,.111,.217,h+.163,base=True)
    box('檐口',x,.136,z-.156,w+.398,.348,.078,base=True)
    if cap:fan_lintel(x,.051,z+h+.061,w)
    if unit:
        place('外墙 · 空调室外机',x+(.178 if floor==1 else .016),.014,z-.779,0,.968)
    if floor==0:
        for u in seql(-w*.46,w*.46,12):
            box('铝',x+u,.202,z+.027,.019,.029,h-.086,.631)
        for k in (.241,1.271):
            box('铝',x,.207,z+k,w+.122,.033,.027,.658)

def facing(code,v0,v1,glazing):
    # Six full bays in each wing can be counted in the two front-gate photos.
    # Slender piers carry a continuous cornice. Individual sills remain recessed.
    span=(v1-v0)*S
    pitch=(span-.777)/6
    z=11.636
    with at(*P(EAST,(v0+v1)/2),-pi/2):
        for j in range(7):pilaster((j-3)*pitch,z,j in (0,6))
        moulding(span,z)
        roof_rail(span,.287,z+.22,12)
        # The higher mounting positions are conspicuous on the gate photographs.
        equipment={7:[(0,2),(1,1),(1,2),(4,2),(5,1)],8:[(0,2),(1,1),(2,2),(4,1),(5,2)],
                   9:[(0,1),(0,2),(1,2),(3,2),(4,2),(5,1),(5,2)],10:[(0,2),(1,1),(3,2),(4,2)]}
        for i in range(6):
            u=(i-2.5)*pitch
            for k in range(3):
                sash(glazing,u,k,k!=1,(i,k) in equipment[code],(.916,.891,.932,.817,.878,.964)[(4*i+k+code)%6])
            for h in (3.968,7.693):
                box('外墙竖缝',u,.012,h,pitch-.893,.038,.024)
            if i in (1,4):
                box('楼脚拉毛',u,.039,.283,.732,.087,.331)
                for k in range(6):box('檐口',u,.091,.313+.046*k,.694,.039,.023)
        for s in (-1,1):
            wings.pipe(s*(3*pitch-.731),.106,z-.538,False)

def returns(code,lo,v0,v1,sg,glazing):
    # The seventh bay is slightly higher, then the single window shoulder
    # of the tower. This creates three roof levels either side of the pediment.
    depth=(920.53-EAST)*S
    w=(v1-v0)*S
    with at(*P(EAST,(v0+v1)/2),-pi/2):
        foundation(0,(depth-.49)/2,w-.029,depth+.49,12.063,foot='楼脚拉毛')
        with at(0,depth):
            moulding(w,12.063)
            roof_rail(w,.286,12.283,2)
            for t in (-1,1):pilaster(t*(.5*w-.341),12.063)
            for i in range(3):sash(glazing,0,i,i!=1,i==2 and code in (7,8,9))
        # Return from the ledge to the front of the recessed row.
        with at(sg*(w/2-.004),depth*.5,0,-sg*pi/2):
            for z,h in ((3.513,.272),(11.741,.177),(12.095,.193)):
                box('檐口',0,.123,z,depth+.456,.41,h,base=True)
            box('灰泥',0,.046,1.282,1.239,.134,1.571)
            for h in (1.304,2.786):box('檐口',0,.138,h,1.352,.193,.107,base=True)
    # Close the blank upper wall between the centre and side returns.
    block('瓷砖',lo,v0+.017,EAST+.11,v1-.014,11.61,.456)
    block('檐口',lo-.142,v0-.114,EAST+.221,v1+.117,12.02,.139)
    block('屋面沥青',lo+.32,v0+.23,EAST+.17,v1-.274,12.165,.057,.846)

def rear_windows(glazing,u,v0,v1,n,stair=False,entrance=-1,air=False):
    w=(v1-v0)*S
    gap=(w-.544)/n
    with at(*P(u,(v0+v1)*.5),pi/2):
        for i in range(n):
            x=(i+.5-.5*n)*gap
            for k in range(3):
                if entrance==i and k==0:
                    porch_door(x,0,min(3.894,gap-.244))
                    continue
                if stair:
                    glazing(x,.008,k*3.72+.779,min(1.844,gap*.589),2.369,'plain')
                else:
                    glazing(x,.008,k*3.72+1.057,min(1.942,gap*.62),2.017,'plain',air and k==2 and i%3==0,
                            (.823,.857,.971,.935)[(i+2*k)%4])
                if k==0:
                    ww=min(1.94,gap*.6)
                    for a in seql(-ww*.45,ww*.45,11):
                        box('铝',x+a,.188,1.114,.017,.029,1.89,.78)
        for z,k,dy,th in [(3.511,'外墙竖缝',.044,.058),(3.62,'檐口',.104,.113),
                           (11.251,'外墙竖缝',.081,.119),(11.387,'檐口',.114,.143)]:
            box(k,0,dy,z,w,.157,th,base=True)
        for x in (-w*.5+.144,w*.5-.144):
            wings.pipe(x,.124,11.653)
        for t in range(n+1):
            x=(t-.5*n)*gap
            box('瓷砖',x,.036,.415,.175,.149,10.823,grad=.83)
        box('檐口',0,.026,11.811,w+.136,.287,.502,base=True)
        box('磁白',0,.055,12.311,w+.225,.366,.091,base=True)

def porch_door(x,y,w):
    porches.stoop(x,y+.01,w+.367,2,.979,.311,.153,'走廊水刷石')
    porches.glazed_entry(x,y+.043,.345,w,2.841,4,True,'铝')
    box('檐板暗边',x,y+.787,3.263,w+.606,1.683,.147,base=True)
    box('檐口',x,y+.796,3.398,w+.663,1.694,.138,base=True)
    for s in (-1,1):
        tube('支架',(x+s*w*.397,y+.06,4.103),(x+s*w*.397,y+1.359,3.291),.035,N=8)

def back_bay(code,glazing):
    # The two narrow northern office blocks have staggered stair towers.
    # Their turns are mirrored, on opposite sides of the north arch.
    origin,sg=(465.78,-1) if code==7 else (518.04,1)
    def vv(x):return origin+sg*x
    def span(a,b):return sorted((vv(a),vv(b)))
    for i,(u,umax,a,b,h) in enumerate([(886.46,898.66,0,8.161,11.812),
                                        (891.71,898.564,8.161,15.286,11.585)]):
        va,vb=span(a,b)
        with at(*P((u+umax)/2,(va+vb)*.5)):
            foundation(0,0,(umax-u)*S,(vb-va)*S-.014,h,foot='楼脚拉毛')
        rear_windows(glazing,u,va,vb,1,stair=i==0,entrance=0 if not i else -1)
        if i==0 and code==7:
            with at(*P(u,(va+vb)*.5),pi/2):sign('行政楼',2.01,.386,0,1.657,3.124)
        for v,t in [(va,1),(vb,-1)]:
            if (i==0 and v==vv(b)) or (i==1 and v==vv(a)):continue
            with at(*P((u+umax)/2,v),pi if t>0 else 0):
                for z in (3.521,11.341):
                    box('檐口',0,.01,z,(umax-u)*S+.156,.354,.155,base=True)
                if i==0:
                    for j in range(3):glazing(0,0,1.239+j*3.722,1.214,1.741)
        if i==0:
            with at(*P(889.081,vv(b)),pi if sg<0 else 0):
                for j in range(3):glazing(0,.008,1.494+j*3.72,.857,1.136)
    if code==7:
        rear_windows(glazing,898.52,418.53,vv(15.286),4,air=True)
        rear_windows(glazing,898.52,vv(0),473.31,1,stair=True)
    else:
        rear_windows(glazing,898.51,509.46,vv(0),1,stair=True)
        rear_windows(glazing,898.51,vv(15.286),564.14,4,air=True)

def southern_rear(code,glazing):
    # The southern pair are full-depth buildings. The projecting low end
    # on 10 follows a continuous ledge on the rectified roof.
    if code==9:
        rear_windows(glazing,879.34,598.89,653.68,7,entrance=5,air=True)
    else:
        rear_windows(glazing,879.51,690.61,699.09,1)
        with at(*P(878.815,722.11)):
            foundation(0,0,1.601,21.94,11.482,foot='楼脚拉毛')
        rear_windows(glazing,877.14,699.16,745.06,6,entrance=1,air=True)
        for v,az in [(699.13,pi),(745.11,0)]:
            with at(*P(878.381,v),az):
                for k in range(3):box('灰泥',0,.043,.727+3.728*k,.885,.128,2.66)
    # The blank inner end is set back from the arch. Windows only where
    # the side wall is exposed, west of the teal porch canopy.
    u=879.36;end=893.38
    v=653.68 if code==9 else 690.61
    with at(*P((u+end)/2,v),0 if code==9 else pi):
        for k in range(3):
            for s in (-1,1):
                glazing(1.442*s,.004,1.139+3.72*k,1.76,2.037)
        wings.pipe(0,.154,11.628)
        for z in (3.528,11.451):box('檐口',0,.022,z,6.823,.298,.155,base=True)

def offices(glazing):
    for code,(u,v0,v1,sg) in COURTS.items():
        with group(label(code),ACA):
            cx,cy=(u+EAST)/2,(v0+v1)/2
            w,d=(EAST-u)*S,(v1-v0)*S
            with at(*P(cx,cy)):
                foundation(0,0,w,d,11.636,foot='楼脚拉毛')
                rect('屋面沥青',0,0,w-.344,d-.424,11.878,.856)
                # Local drains, joint strips and small staggered vent heads.
                for a in range(1,7):
                    y=(a/7-.5)*d
                    box('檐板暗边',0,y,11.883,w-.466,.031,.007,.819)
                for a in range(2 if code in (7,8) else 3):
                    x=w*(.224-.522*(a%2));y=d*(-.274+.259*a)
                    col('板岩',x,y,11.869,.152,.611,11)
                    col('檐板暗边',x,y,12.498,.234,.076,11)
                    col('铝',x,y,12.405,.138,.125,11)
            step0=8.122
            a,b=(v0+step0,v1) if sg<0 else (v0,v1-step0)
            facing(code,a,b,glazing)
            ta,tb=(v0,a) if sg<0 else (b,v1)
            returns(code,u,ta,tb,sg,glazing)
            if code in (7,8):back_bay(code,glazing)
            else:southern_rear(code,glazing)
            if code in (7,10):
                # Narrow shoulders between 07/10 and the end buildings.
                va,vb=(409.71,418.52) if code==7 else (745.42,753.94)
                left=908.08 if code==7 else 883.65
                right=925.39
                with at(*P((left+right)/2,(va+vb)/2)):
                    foundation(0,0,(right-left)*S,(vb-va)*S,12.506,foot='楼脚拉毛')
                with at(*P(right,(va+vb)*.5),-pi/2):
                    span=(vb-va)*S
                    for s in (-1,1):pilaster(s*(span/2-.401),12.506)
                    for k in range(3):sash(glazing,0,k,k!=1)
                    moulding(span,12.506)
                    roof_rail(span,.295,12.726,2)
                with at(*P(left,(va+vb)*.5),pi/2):
                    for j in range(3):glazing(0,.005,.838+3.73*j,1.721,2.203)
