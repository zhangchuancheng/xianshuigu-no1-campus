from finishes import *
import reading,porches,teaching,lecture,classrooms,east_front
from portico import arch
import wings, entry_court, end_towers
rr=random.Random(517)
def fittings():
    # Brackets, condensate line and a real projecting metal cabinet. The
    # circular grille and fan are baked onto the replaceable front cover.
    with group('外墙 · 空调室外机',ACA,asset=True,detail='fitting'):
        box('空调机身',0,.251,.046,.874,.354,.578,1,base=True)
        wall('风扇外罩',-.433,.431,.433,.431,.05,.571,uv=uvrect())
        box('空调机身',0,.249,.623,.891,.376,.024,base=True)
        for j in range(5):
            box('支架',-.439,.119+.064*j,.092,.005,.029,.447)
        for s in [-1,1]:
            box('支架',s*.267,.221,.015,.039,.444,.027)
            box('支架',s*.267,.016,-.137,.057,.035,.51)
            tube('支架',(s*.267,.016,-.125),(s*.267,.338,.014),.014,N=4)
        chain('空调机身',[(.413,.19,.179),(.525,.192,.196),(.649,.151,.337),
                       (.81,.109,.681),(.852,.119,.821),(.86,.032,.893)],.024,6)
        chain('勒脚',[(.426,.211,.137),(.552,.202,.15),(.677,.138,.302),(.794,.036,.487)],.009,4)
def glazing(x,y,z,w,h,style='plain',air=False,bright=1):
    # Recess, inner frame, individual transoms and an overhanging sill
    wall('阴缝',x-w/2-.075,y+.016,x+w/2+.075,y+.016,z-.085,h+.16,.72)
    u,v=rr.randrange(4)/4,rr.randrange(4)/4
    wall('窗',x-w/2,y+.047,x+w/2,y+.047,z,h,bright,uvrect(.248,.248,u+.001,v+.001))
    frame='塑钢' if style in ('classic','eu_plain') else '窗框'
    for d in [-1,1]:
        box(frame,x+d*(w/2+.02),y+.086,z-.06,.066,.107,h+.14)
    for a in (0,h*.74,h):
        box(frame,x,y+.074,z+a-.026,w+.039,.062,.058)
    parts=2 if w<2.4 else 3 if w<3.6 else 4
    for j in range(1,parts):
        u=x-w/2+w*j/parts
        box(frame,u,y+.083,z,.045,.052,h)
    if style in ['stair','lib']:
        for a in [h*.23,h*.5]:
            box('窗框',x,y+.083,z+a,w,.057,.05)
    box('檐口',x,y+.122,z-.103,w+.3,.29,.09)
    if style=='classic':
        yy=y+.17;hh=z+h+.19
        for side in [-1,1]:box('阴缝',x+side*(w*.5+.076),y+.106,z+h-.163,.143,.209,.361,base=True)
        box('檐口',x,yy,hh-.10,w+.39,.34,.12,base=True)
        face('灰泥',[(x-w*.59,yy+.075,hh),(x+w*.59,yy+.075,hh),(x,yy+.075,hh+.39)])
        for side in [-1,1]:
            tube('檐口',(x,yy+.15,hh+.38),(x+side*(w*.6+.1),yy+.15,hh),.078,N=5)
    if air:
        a=x+w*.19
        place('外墙 · 空调室外机',a,y+.016,z-.79,0,.946 if w<1.61 else 1.)
def parapet(w,y,z):
    box('檐口',0,y,z,w+.5,.57,.18,base=True)
    n=round(w/1.4)
    for x in seql(-w*.5,w*.5,n+1):
        box('瓷砖',x,y,z+.17,.21,.25,.42)
    box('檐口',0,y,z+.57,w+.21,.32,.16)
def facade(w,depth,floors=4,style='plain',front=True,back=True,sides=True,entrance=True,span=3.45,fh=3.72,base=.0):
    h=floors*fh+.47
    for r,l,a in [(0,w,0),(1,w,pi),(2,depth,pi/2),(3,depth,-pi/2)]:
        if (r==0 and not front) or (r==1 and not back) or (r>=2 and not sides):continue
        with at(a=a):
            y=(depth if r<=1 else w)/2
            classic=style=='classic' and r==0
            n=max(1,round((l-.75)/span))
            gap=(l-1.14)/n
            for i in range(n):
                x=gap*(i+.5-n/2)
                main=entrance and r==0 and abs(x)<2.15
                ww=min(gap*(.54 if classic else .465 if style=='dorm' else .77),2.94)
                if main and style not in ['classic','dorm']:
                    box('灰泥',x,y+.10,base,gap,.22,h)
                if r>=2 and i!=n//2 and style in ['dorm','plain']:continue
                for k in range(floors):
                    if main and k==0:continue
                    if (r==2 or r==3) and i==n//2:
                        glazing(x,y,base+k*fh+.57,ww*.76,fh-.73,'stair')
                    elif style=='dorm':
                        glazing(x,y,base+k*fh+1.045,ww,fh-1.67,'dorm',rr.random()<.079 and k>0,rr.uniform(.82,.996))
                    elif main and not classic:
                        glazing(x,y+.23,base+k*fh+.40,ww+.20,fh-.50,'stair')
                    else:
                        frame='plain' if not classic else ('eu_plain' if 0<k<floors-1 else 'classic')
                        air=rr.random()<(.58 if classic and k>0 else .13) and k>0
                        glazing(x,y,base+k*fh+1.0,ww,fh-1.53,frame,air,rr.uniform(.83,1))
            if entrance and r==0:
                door(0,y+.24,4.8 if n>=4 else 3.3,fh-.74)
                box('檐口',0,y+1.04,fh-.41,6 if n>=4 else 4.2,2.36,.24,base=True)
                box('老金',0,y+2.19,fh-.33,5.9 if n>=4 else 4.2,.08,.10)
            if classic:
                for i in range(n+1):
                    u=gap*(i-n/2)
                    box('灰泥',u,y+.16,.4,.56,.561,h-.53,grad=.83)
                    for z,d in [(.42,.35),(1.,.10),(fh-.16,.14),(fh+.17,.08),(h-.67,.18),(h-.44,.26)]:
                        box('檐口',u,y+.17,z,.856,.75,d,base=True)
                    for dz,wd in [(.738,.65),(.561,.713),(.284,.906)]:
                        box('檐口',u,y+.209,h-dz,wd,wd*.87,.071,base=True)
                for z in [fh-.25,h-.34,h-.11]:
                    box('檐口',0,y+.176,z,l+.28,.78,.15,base=True)
                parapet(l,y,h+.16)

def regular(code,x1,y1,x2,y2,floors,style='plain',a=0,layer=ACA,entrance=True,span=3.46,fh=3.72,foot='勒脚',sides=True,name=None):
    w=(x2-x1)*S;d=(y2-y1)*S
    if abs(sin(a))>.8:w,d=d,w
    with group(name or label(code),layer,*P((x1+x2)/2,(y1+y2)/2),a):
        h=floors*fh+.47
        foundation(0,0,w,d,h,foot=foot)
        facade(w,d,floors,style,front=code!=1,back=code!=1,sides=sides,entrance=entrance,span=span,fh=fh)
        if code==1:
            rect('屋面沥青',0,0,w-.36,d-.36,h+.241,.877)
        for x in [-w*.28,w*.28]:
            box('檐口',x,-d*.28,h+.21,2.28,1.43,.46)
            box('板岩',x,-d*.28,h+.67,2.42,1.48,.09)
        if style=='plain' and floors>2 and code!=1:
            box('瓷砖',0,0,h+.15,5.7,4.7,2.08)
            box('檐口',0,0,h+2.23,6.1,5.1,.23)
            wall('暗框',-1.55,2.36,1.55,2.36,h+.78,.83)

def main_tower():
    with group('01  正立面 · 敦品励学',ACA,*P(908.43,581.53),-pi/2):
        y=7.45
        # The upper 4th storey is a tower at the *end* of A, with two
        # much shallower, three storey shoulders that face the forecourt.
        foundation(0,2.746,16.14,9.408,11.63)
        foundation(0,2.913,8.713,11.694,16.13)
        # Closed returns either side of the high central roof.
        for s in (-1,1):
            foundation(s*6.215,-3.346,3.806,2.964,11.603)
            with at(s*6.215,-4.828,0,pi):
                for i in range(3):
                    glazing(0,.004,.971+3.72*i,1.72,2.216,'plain')
            with at(s*4.346,-2.935,0,-s*pi/2):
                box('灰泥',-s*5.843,.04,13.015,11.658,.121,2.831)
                for j in seql(0,11.596,7):
                    box('瓷砖',-s*j,.037,16.31,.144,.192,.77)
                box('檐口',-s*5.844,.045,16.947,11.836,.223,.146,base=True)
        with at(0,-2.935,0,pi):
            parapet(8.716,.006,16.334)
        for s in [-1,1]:
            for k in [1,2]:
                glazing(s*6.163,y,1.06+k*3.73,1.72,2.14,'classic' if k==2 else 'eu_plain',k==1 and s<0)
            for u in [4.422,7.895]:
                box('灰泥',u*s,y+.22,.15,.55,.58,11.59,grad=.78)
                for z in [3.66,11.26,11.58]:
                    box('檐口',u*s,y+.27,z,.88,.85,.21,base=True)
            box('灰泥',3.96*s,8.92,.25,.49,.37,15.39)
            box('檐口',3.96*s,8.94,13.3,.74,.64,.27,base=True)
        parapet(16.016,y+.18,11.85)
        for s in (-1,1):
            x=s*6.215
            box('灰泥',x,y+.19,11.656,3.652,.456,.986)
            for z,w in [(12.477,3.835),(12.631,3.912)]:
                box('檐口',x,y+.174,z,w,.829,.164,base=True)
            box('板岩',x,y+.174,12.796,3.954,.842,.072)
            for m in (-1,0,1):box('瓷砖',x+m*1.356,y+.16,12.868,.183,.23,.447)
            box('檐口',x,y+.169,13.315,3.832,.308,.137)
        parapet(8.88,8.72,16.33)
        for z in (4.43,7.562,10.825):
            glazing(0,8.79,z,1.79,2.085,'classic' if z>10 else 'eu_plain',z>10)
            for t in [-.173,2.315]:
                box('阴缝',0,8.779,z+t,7.252,.046,.022,.767)
        for x in seql(-4.161,4.161,37):
            box('檐口',x,9.131,15.554,.123,.248,.171,base=True)
        for side in [-1,1]:
            x=side*3.974
            box('檐口',x,9.108,13.657,.789,.512,.157,base=True)
            for deltax in [-.143,.143]:
                box('阴缝',x+deltax,9.112,3.84,.016,.021,9.452,.917)
        for z in [13.83,15.74,15.96,16.25]:
            box('檐口',0,8.96,z,9.12,.68,.16,base=True)
        # Classical triangular tympanum, enclosing frame and mouldings
        for s in [-1,1]:
            for z,r,k in [(13.91,.147,'檐口'),(13.661,.086,'檐口'),(13.78,.046,'外墙竖缝'),(13.547,.043,'檐板暗边')]:
                tube(k,(0,9.23,z+1.44),(s*4.18,9.23,z),r,N=6)
            for i in range(1,15):
                f=i/15
                box('檐口',s*4.124*f,9.097,13.412+1.436*(1-f),.139,.196,.137,base=True)
        face('石灰',[(-3.69,9.025,13.94),(3.69,9.025,13.94),(0,9.025,15.211)],t=.874)
        for j in range(11):
            phi=j*tau/11
            tube('磁白',(0,9.095,14.369),(.71*cos(phi),9.081,14.369+.257*sin(phi)),.055,.019,6)
        door(0,8.98,4.83,3.36)
        for x in [-6.16,6.16]:glazing(x,7.45,.91,1.741,2.14,'classic')
        for x in [-4,4]:
            col('磁白',x,12.3,.06,.272,4.12,20)
            col('檐口',x,12.3,.05,.35,.28,20)
            solid(x,12.3,.58,.58)
        for side in [-1,1]:
            box('灰泥',side*8.02,11.52,0,.75,2.28,5.53)
            solid(side*8.02,11.52,.79,2.28)
        box('瓷砖',0,10.24,4.07,16.82,4.85,.41,base=True)
        box('灰泥',0,12.45,5.00,16.82,.48,1.16,base=True)
        box('檐口',0,12.48,6.14,16.9,.55,.079,base=True)
        for x in [-7.96,0,7.96]:box('灰泥',x,12.38,4.44,.53,.56,.59)
        for z in (6.411,7.769,8.014):
            box('铜',0,12.281,z,10.236,.034,.025)
        for x in [-4.2,-1.4,1.4,4.2]:
            for s in [-.41,.41]:tube('铝',(x+s,12.29,6.13),(x+s,12.29,8.09),.018,N=4)
            tube('支架',(x,11.47,6.12),(x,12.29,7.92),.025,N=4)
            for v in (6.92,7.541):
                box('支架',x,12.31,v,1.59,.062,.043)
                for s in (-.41,.41):box('支架',x+s,12.38,v,.04,.185,.04)
        sign('敦品励学',11.2,2.081,0,12.42,6.324,'gold','kai')
        sign('砥砺品德',5.46,1.146,-4,12.73,5.021,'bronze','kai')
        sign('勤奋学习',5.46,1.146,4,12.73,5.021,'bronze','kai')
        for s in (-1,1):
            with at(s*8.057,6.474,0,-s*pi/2):
                # The intermediate step hides the inner part of this return.
                for k in range(3):
                    glazing(0,.037,1.054+k*3.73,.817,2.056,'eu_plain')
                for z in (3.605,3.737,11.27,11.57,12.576):
                    box('檐口',s*1.824,.047,z,6.056,.243,.115,base=True)
                box('灰泥',s*1.821,-.059,11.661,5.645,.158,.921)
                box('板岩',s*1.838,.016,12.689,5.975,.267,.081)

def close_curved_room(radius,west,quarter=False):
    # A shell stops footsteps but still allows a map landing inside. Fill the
    # sealed floor with strips. The outside is still defined by the true arc.
    n=ceil(radius/.246);pitch=radius/n
    for j in range(n):
        x=(j+.5)*pitch
        y=sqrt(max(.0001,(radius-.017)**2-x*x))
        if quarter:
            solid(-x,-y*.5,pitch+.008,y)
            solid(-y*.5,-x,y,pitch+.008)
        else:
            solid(-x if west else x,0,pitch+.008,y*2)
            for s in [-1,1]:solid(-y*.5 if west else y*.5,s*x,y,pitch+.008)

def curved_corner(name,layer,px,py,r,h,floors,a=pi,b=pi*1.5,glazed=False,rail=False):
    with group(name,layer,*P(px,py)):
        close_curved_room(r,cos((a+b)*.5)<0,abs(b-a)<pi*.8)
        n=round(25*abs(b-a)/pi)
        facade_random=rr.getstate()
        for i in range(n):
            f=mix(a,b,i/n);g=mix(a,b,(i+1)/n)
            p=(r*cos(f),r*sin(f));q=(r*cos(g),r*sin(g));l=dist(p,q)
            wall('瓷砖',*q,*p,0,h,cols=[.76,.76,1,1])
            wall('勒脚',*q,*p,0,.38)
            face('防水层',[(0,0,h),(*q,h),(*p,h)],[(0,0),(q[0]/3,q[1]/3),(p[0]/3,p[1]/3)])
            beam('檐口',p,q,.23,h-.14,.34)
            hitline(p,q,.25)
            with at((p[0]+q[0])*.5,(p[1]+q[1])*.5,0,(g+f)*.5-pi*.5):
                if glazed:
                    for j in range(floors):
                        wall('蓝窗',-l*.504,.061,l*.504,.061,.63+j*h/floors,h/floors-.65,.95)
                        box('窗框',0,.088,.63+j*h/floors,l+.04,.12,.087)
                    box('窗框',-l*.5,.091,.19,.096,.15,h-.35)
                elif i%2:
                    for j in range(floors):
                        base=1.016+j*(h-.43)/floors
                        glazing(0,.026,base,l*.817,2.167,bright=.797 if (i+j)%7==1 else .955)
                        # Slim, splayed masonry edges on the cylindrical stairwell.
                        for side in [-1,1]:
                            box('灰泥',side*(.4085*l+.093),.084,base-.064,.052,.154,2.26,base=True)
                if not glazed:
                    box('檐口',0,.023,.355,l+.009,.078,.079)
                    box('檐口',0,.051,h-.481,l+.03,.166,.122,base=True)
                    box('灰泥',0,.026,h+.192,l+.021,.188,.385,base=True)
                    box('檐口',0,.038,h+.571,l+.038,.264,.112,base=True)
                    if i in [2,n-3]:
                        col('窗框',0,.12,.079,.053,h-.623,11)
                        for j in range(6):
                            box('支架',0,.079,1.251+2.456*j,.154,.214,.042)
                        tube('窗框',(0,.12,.494),(0,.336,.263),.059,N=11)
                if rail:box('栏杆',-l*.5,0,h,.043,.05,1.58)
            if rail:
                for z in (.31,.85,1.21):beam('栏杆',p,q,.04,h+z,.04)
                beam('板岩',p,q,1.07,h+1.55,.195,base=True)
        rr.setstate(facade_random)
        for u in [a,b]:
            p=(cos(u)*r,sin(u)*r)
            wall('瓷砖',0,0,*p,0,h)
            hitline((0,0),p,.12)

def auditorium():
    with group(label(6),ACA,*P(*lecture.CENTRE)):
        radius=lecture.RADIUS
        close_curved_room(radius,True,True)
        # Reserve one set of pane samples for the full window rhythm. Both
        # wings retain the same glazing pattern if the end entrance moves.
        panels=[(rr.randrange(4)/4+.001,rr.randrange(4)/4+.001) for i in range(12)]
        lecture.face_ring(panels)
        lecture.membrane()
        # The straight side returns diagonally into the short passage to A.
        other_windows=rr.getstate()
        lecture.rear(glazing)
        rr.setstate(other_windows)
        lecture.courts()
    lecture.creeper()

def academic():
    fittings()
    # Central axis and east facade. The archways are kept open for walking.
    regular(1,724.18,572.36,902.34,590.91,4,'plain',0,ACA,True,3.64,sides=False)
    with group('01  教学楼中段楼梯间',ACA,*P(816.51,581.62)):
        foundation(0,0,26.836,12.974,15.62)
        teaching.stair_core()
        with at(0,-6.49,0,pi):teaching.north_entry(glazing)
        wings.south_entry(glazing)
        for x in (-1.495,.854):wings.ventilator(x,-2.154,16.124,.896)
        box('板岩',5.491,-4.923,15.85,1.347,1.342,.282)
        box('风帽铝板',5.491,-4.923,16.135,1.444,1.436,.031)
    wings.north_classrooms(glazing)
    wings.south_classrooms(glazing)
    teaching.notice_assets()
    main_tower()
    east_front.offices(glazing)
    arch(True)
    arch(False)
    # North courtyard
    reading.library_blocks(glazing)
    wings.west_library(glazing)
    reading.forecourt()
    reading.laboratory_stairs()
    wings.laboratory(glazing)
    end_towers.pavilion(5,908.63,926.38,401.48,16.38,5,glazing)
    auditorium()
    classrooms.south_campus()
    classrooms.west_campus()

def gate():
    with group(label(31),GATE,*P(entry_court.STONE,entry_court.AXIS),-pi/2):
        # Polished red granite is inclined at the top. Lettering follows the stone face.
        half=5.48;z0=.786;z1=2.572;toe=.731;back=-.167
        box('门石座',0,-.02,.028,11.01,1.54,.765,.9)
        for j in seql(-4.33,4.33,9):tube('勒脚',(j,.754,.036),(j,.754,.782),.004,N=4,t=.69)
        box('门石',0,-.455,z0,half*2,.52,z1-z0,.86)
        face('门石',[(-half,toe,z0),(half,toe,z0),(half,back,z1),(-half,back,z1)],uvrect(7,1))
        for u in [-1,1]:
            face('门石',[(half*u,toe,z0),(half*u,back,z1),(half*u,-.713,z1),(half*u,-.713,z0)])
        box('门石',0,-.441,z1-.021,half*2+.06,.587,.061)
        for x in seql(-half,half,10)[1:-1]:
            tube('勒脚',(x,toe+.007,z0),(x,back+.007,z1),.005,N=4)
        solid(0,0,11.02,1.54)
        slope=atan2(toe-back,z1-z0)
        sign('天津市咸水沽第一中学',9.424,.912,-.302,toe-.656*sin(slope),z0+.656*cos(slope),'gold','calli',.021,slope)
        for j,c in enumerate('周汝昌'):
            t=.966-j*.291
            sign(c,.307,.298,4.943,toe-t*sin(slope),z0+t*cos(slope),'gold','calli',.009,slope)
        for z in [.671,1.347]:
            p=toe-z*sin(slope)+.003;h=z0+z*cos(slope)
            tube('勒脚',(-half,p,h),(half,p,h),.0034,N=4,t=.79)
        for xp in [-4.164,-1.388,1.388,4.164]:
            solid(xp,1.384,.43,.45,'post')
            box('暗框',xp,1.363,.332,.419,.141,.312)
            for j in range(7):box('支架',xp,1.464,.397+j*.035,.376,.018,.008)
            for s in [-1,1]:
                box('铝',xp+s*.201,1.383,.383,.021,.134,.257)
                tube('支架',(xp+s*.186,1.391,.354),(xp+s*.191,1.391,.496),.022,.021,6)
            tube('黑漆',(xp,1.349,.281),(xp+.134,1.301,.028),.011,.012,5)
            for dx in [-.198,.198]:
                box('基石',xp+dx,1.41,.018,.051,.446,.357)
            box('基石',xp,1.41,.344,.439,.455,.042)
            for j in range(9):
                box('黑漆',xp-.17+.0425*j,1.449,.411,.013,.034,.214)
            box('铝',xp,1.393,.64,.422,.175,.022)
            wall('路灯',xp-.184,1.289,xp+.184,1.289,.389,.228)
        for s in [-1,1]:
            for j in range(11):
                x=s*(10.373-.1355*j)
                for p in [-1,1]:
                    tube('栏杆',(x-.17*p,.1,.22),(x+.17*p,.1,1.28),.022,N=5)
                for a in [.034,.296]:
                    box('黑漆',x,a,.18,.05,.051,1.274)
                    for b in (.438,.861):box('支架',x,a+.032,b,.061,.017,.015)
                box('栏杆',x,.164,1.421,.061,.32,.066)
                if j%2==0:box('黑漆',x,.17,.027,.087,.34,.15)
            box('栏杆',s*8.821,.167,.081,.38,.69,1.314)
            box('暗框',s*8.821,.53,.4,.31,.042,.58)
            for h in (.177,1.138,1.322):
                box('铝',s*8.821,.168,h,.413,.721,.051)
            box('深窗',s*8.821,.549,1.221,.308,.035,.098)
            solid(s*9.516,.18,1.783,.773)
        for i in [-1,1]:
            for p in [7.168,8.32]:
                x=i*p
                col('栏杆',x,2.19,.02,.068,.65,10)
                col('黄漆',x,2.19,.28,.072,.108,10)
                col('黄漆',x,2.19,.48,.072,.108,10)
                solid(x,2.19,.138,.138)
        # Stone joints and fine chips on the edges of the inclined cladding.
        for u in [-1,1]:
            for v in seql(.28,1.92,5):
                tube('勒脚',(half*u,toe-v*sin(slope),z0+v*cos(slope)),(half*u,-.713,z0+v*cos(slope)),.006,N=4,t=.83)
        # Parking grid in front of the entry
        for s in [-1,1]:
            for i in range(8):
                u=-11.68+i*2.74
                line('黄漆',(u,2.29 if s>0 else 5.32),(u+3.76,5.32 if s>0 else 2.29),.103,.046,.898)
        for v in [2.26,5.31]:line('黄漆',(-11.64,v),(11.46,v),.103,.048,.926)
    entry_court.houses(glazing)
    with group('东门广场与花坛',GATE):
        entry_court.plaza()
        # Small winged stone, seen through the northern arch
        with at(*P(979.62,491.365),pi/2):
            box('门石',0,0,0,3.33,2.5,.21)
            box('门石',0,0,.21,2.68,2.05,2.52)
            box('门石',0,0,2.72,2.92,2.22,.18)
            solid(0,0,3.12,2.45)
            oval('浅赭石',.321,.014,4.294,.578,.588,.575,1,24,14)
            for x in (-.631,.631):
                col('石灰',x,0,2.889,.258,.406,12,r2=.339)
            oval('浅赭石',0,0,3.338,1.231,.723,.252,1,22,7)
            # Two long flowing stone leaves and a lower curled return around the ball.
            for j in range(3):
                def blade(u):
                    return ((1.19,1.24,.65)[j]*u-(.682,.782,.596)[j]*sin(pi*u)
                            +(-.641,-.133,-.179)[j]+.214*cos(u*pi*1.6),
                            (-.23,.017,.29)[j]+.121*sin(pi*u),
                            3.403+(4.184,3.382,2.505)[j]*u)
                def curve(t,a):
                    x,y,z=blade(t)
                    weight=(.263+.191*sin(1.48*pi*t))*(1-t**3)+.009
                    if j==2:weight*=.713
                    dx=(blade(t+.001)[0]-blade(t-.001)[0])/.002
                    r=sqrt(1+(dx/3.5)**2)
                    return x+cos(a)*weight/r,y+sin(a)*weight*.53,z-cos(a)*weight*dx/3.5/r
                for k in range(30):
                    for p in range(10):
                        a,b=p*tau/10,(p+1)*tau/10
                        t,q=k/30,(k+1)/30
                        face('浅赭石',[curve(t,a),curve(q,a),curve(q,b),curve(t,b)])
            for z in (1.021,1.867):box('勒脚',0,0,z,2.693,2.063,.014,.617)
            box('勒脚',0,1.032,.219,.012,.011,2.508,.751)
        # The second sculpture is only visible in plan. Its design is provisional.
        with at(*P(979.12,672.145),-pi/2):
            box('基石',0,0,0,2.63,1.72,.21)
            for s in [-1,1]:
                tube('铜',(s*.88,0,.19),(s*.22,0,2.2),.096,N=8)
            chain('铜',[(.85*cos(i*tau/40),0,2.96+.85*sin(i*tau/40)) for i in range(41)],.087,8)
            for k in [-1,1]:
                for i in range(11):
                    a,b=i/10,(i+1)/10
                    def pt(t):return (.59*k*sin(pi*t),.01,2.36+1.18*t)
                    tube('铜',pt(a),pt(b),.055,N=6)
            solid(0,0,2.66,1.76)


def housing():
    import residences
    for num in residences.WINGS:residences.dorm(num)
    residences.service_yard(facade,glazing)
    from grandstand import office,storage_door
    office()
    with group(label(28),RES,*P(*centers[27]),-pi/2):
        # A low two-tone roof with a smaller concrete wing on the south.
        foundation(3.984,0,15.361,15.901,3.65,cap=False)
        foundation(-7.691,0,8.047,15.794,3.288,cap=False)
        box('檐口',-7.691,0,3.288,8.239,16.084,.201,.927,base=True)
        box('板岩',3.984,0,3.613,15.628,16.116,.131,base=True)
        for sx in [-1,1]:
            ridge=(3.984+7.801*sx)
            for side in [-1,1]:
                face('锈钢',[(3.984,0,4.34),(ridge,0,4.04),(ridge,8.04*side,3.756),(3.984,8.04*side,3.892)],t=.67 if sx>0 else .601)
        box('窗框',3.992,0,3.669,15.713,.187,.599,.658)
        storage_door(3.77,7.959,3.29,2.75)
        storage_door(-7.69,7.914,2.48,2.414)
        for x in [-.59,8.19]:
            box('暗框',x,7.962,1.458,2.392,.122,1.474)
            for z in seql(1.56,2.831,13):
                box('铝',x,8.044,z,2.238,.124,.052,.769)
        for s in [-1,1]:
            col('深窗',s*8.447,3.13,3.443,.168,1.46,11)
            col('铝',s*8.447,3.13,4.857,.263,.133,11)
    import service_roofs
    service_roofs.build()
    import south_hall
    south_hall.build()
    porches.canteen(glazing,close_curved_room)
    # An actual roofed passage linking the stairs to the residential alley
    with group('食堂背后长棚',RES):
        for x in seql(554,611,11):
            for v in (288,294):
                col('暗框',X(x),Y(v),0,.052,2.83,7)
                solid(X(x),Y(v),.12,.12)
            beam('暗框',P(x,287),P(x,295),.081,2.81,.094)
        block('板岩',552,286.88,613,295.31,2.92,.117,base=True)
    porches.art_hall(glazing)
    gym()

def gym():
    with group(label(22),SPORT,*P(583.91,716.56),pi):
        w=30.714;d=41.181;h=10.64
        foundation(0,0,w,d,h,foot='褐砖',cap=False)
        for side in [-1,1]:
            with at(a=side*pi/2):
                for x in seql(-18.95,18.95,11):
                    box('灰泥',x,w/2+.12,.34,.62,.96,10.57)
                    box('檐口',x,w/2+.13,10.7,.84,1.23,.34)
                    solid(x,w/2+.12,.63,.956)
                    box('褐砖',x,w/2+.131,.02,.66,.981,.758)
                    for z in (.773,3.568,7.469,10.372):
                        box('檐口',x,w/2+.131,z,.654,.987,.077,base=True)
                    for z in (3.451,7.408,10.337):
                        box('阴缝',x,w/2+.613,z,.638,.033,.03,.97)
                    if x<-15 or x>15:
                        col('窗框',x,w/2+.674,.259,.061,10.586,10)
                        tube('窗框',(x,w/2+.674,.346),(x,w/2+.879,.184),.063,N=9)
                for z in (3.459,3.619,7.423):
                    box('线脚',0,w/2+.014,z,41.157,.05,.025,.907)
                box('褐砖',0,w*.5+.004,.02,41.163,.095,.732)
                for x in seql(-17.055,17.055,10):
                    wall('蓝窗',x-1.35,w/2+.09,x+1.35,w/2+.09,6.05,3.27)
                    box('檐口',x,w/2+.15,5.937,2.889,.369,.127,base=True)
                    for j in [-1,0,1]:
                        box('窗框',x+j*1.28,w/2+.13,6,.081,.086,3.39)
                    box('窗框',x,w/2+.13,7.67,2.71,.08,.085)
        # Low-contrast standing seams and three runs of translucent corrugated
        # sheet follow the changing slope. The actual long axis is north/south.
        rad=15.705;ey=21.092
        mat('体育馆 · 压型瓦','a78e7b','grey_plaster.jpg',8.1,.651,.212,norm=.131)
        mat('体育馆 · 接缝','675950','chalk.jpg',6.1,.699,.324)
        mat('体育馆 · 采光带','e4dbca','chalk.jpg',4.35,.352,.163)
        def vault(x,y,up=0):return (x,y,h+4.502*(1-(x/rad)**2)+up)
        for i in range(72):
            a,b=mix(-rad,rad,i/72),mix(-rad,rad,(i+1)/72)
            v=.816+.081*sin(i*7.81)+.043*cos(i*3.361)
            face('体育馆 · 压型瓦',[vault(a,ey),vault(b,ey),vault(b,-ey),vault(a,-ey)],
                 uvrect(.153,5.827,.153*i,0),v)
            tube('体育馆 · 接缝',vault(a,ey,.016),vault(a,-ey,.016),.018,N=5)
            for yc in (-12.567,0,12.567):
                if abs((a+b)*.5)>9.75:continue
                face('体育馆 · 采光带',[vault(a,yc+.616,.042),vault(b,yc+.616,.042),
                     vault(b,yc-.616,.042),vault(a,yc-.616,.042)],t=.978 if i%2 else .897)
                for s in (-1,1):
                    tube('门厅铝',vault(a,yc+s*.616,.047),vault(b,yc+s*.616,.047),.023,N=5)
                tube('窗框',vault(a,yc+.62,.061),vault(a,yc-.62,.061),.014,N=4)
            for s in (-1,1):
                y=s*(ey-.116)
                face('瓷砖',[(a,y,h-.16),(b,y,h-.16),vault(b,y),vault(a,y)],uvrect(.36,1.18))
                tube('锈钢',vault(a,s*ey,.012),vault(b,s*ey,.012),.108,N=8)
        for s in (-1,1):
            box('体育馆 · 接缝',s*15.764,0,10.502,.321,42.29,.218,base=True)
            for y in seql(-18.95,18.95,5):
                tube('铝',(s*15.771,y,10.52),(s*16.139,y,10.267),.069,N=9)
                col('铝',s*16.139,y,.401,.07,9.911,10)
                tube('铝',(s*16.139,y,.438),(s*16.301,y,.177),.07,N=8)
                for z in (1.09,4.026,6.619,9.637):
                    box('支架',s*16.072,y,z,.277,.207,.048)
        for a in (0,pi):
            with at(a=a):
                with at(y=-.482):porches.gym_front(vault,a==0)
