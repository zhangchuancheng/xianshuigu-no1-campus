"""田径场的直曲段、起跑线、草坪、排水和东侧高网。
沿用 400 米标准跑道的尺度。磨损、绿区边界和旧标线的细节参考跑操航拍。
"""
from finishes import *
import random

R=36.5
L=1.22
HALF=84.39*.5
OUTER=R+8*L
SKIN='橡胶'
FIELD='足球草'
CHALK='运动场 · 跑道漆'
TURQUOISE='运动场 · 投掷区'
LIP='运动场 · 白铝'
INSET='运动场 · 泄水槽'
MESH='运动场 · 网格'
POST='运动场 · 绿钢'
OLD='运动场 · 灰线'
FAWN='运动场 · 黄线'
BLUE='运动场 · 蓝线'
DARK='运动场 · 金属底座'
mat(CHALK,'f8f3df','track.jpg',2.77,.891,norm=.25,kind='paint')
mat(TURQUOISE,'469b86','track.jpg',3.104,.869,norm=.47,kind='paint')
mat(LIP,'d1cec2','chalk.jpg',.94,.52,.23)
mat(INSET,'675c54','grey_plaster.jpg',.81,.857)
mat(MESH,'ffffff','fieldmesh.png',1.176,.57,.169,clip=.316,kind='net')
mat(POST,'245441','chalk.jpg',.865,.536,.32)
mat(DARK,'374741',rough=.498,metal=.424)
mat(OLD,'d3beaa','track.jpg',2.817,.89,norm=.131,kind='paint')
mat(FAWN,'e8b34d','track.jpg',2.611,.897,norm=.28,kind='paint')
mat(BLUE,'4280a1','track.jpg',2.671,.933,norm=.28,kind='paint')

for i in range(3):
    mat(f'场网 · 图解{i}','ffffff',f'fieldboard{i}.jpg',rough=.643)
mat('运动场 · 肋木蓝','466893','chalk.jpg',.45,.43,.299)

def surface():
    # Tile the sprint straight far enough past both curves. The extension
    # is cut clear of all eight printed lane numbers on the west side.
    r=R;b=HALF;ro=OUTER
    rect(SKIN,0,0,2*ro+3.26,2*b+.026,.062)
    step(0,0,2*ro+3.26,2*b+.03,.062)
    for side in (-1,1):
        x0=(r+ro)*side*.5
        for s in (-1,1):
            rect(SKIN,x0,s*(b+14.86),ro-r+2.21,29.761,.064)
            step(x0,s*(b+14.86),ro-r+2.21,29.761,.064)
        for delta in (-1,1):
            x=x0+delta*((ro-r)*.5+.794)
            rect(INSET,x,0,.019,143.711,.066,.733)
        for i in range(9):
            x=side*(r+L*i)
            line(CHALK,(x,-70.43),(x,70.43),.053,.0672,.922 if i in (0,8) else .871)
        for y in (-70.41,70.41):line(OLD,(r*side,y),(ro*side,y),.038,.08,.894)
        for j in range(13):
            v=-b+j*(2*b/12)
            line(CHALK,(side*r,v),(side*(r+.567),v),.057,.084,.941)
            line(CHALK,(side*(ro-1.148),v),(side*(ro+.123),v),.05,.084,.912)
            if j%2==0:line(FAWN,(side*(r+2.433),v),(side*(r+2.701),v),.041,.086)
        # staggered event and changeover marks, with short coloured chevrons
        for i in range(8):
            x1=side*(r+i*L)
            for t,v0 in enumerate([-26.439,7.466,32.26]):
                y=(v0+(.172 if t!=1 else -.167)*(i+.177)*pi)*side
                for d in (-1,1):
                    uv=[(x1+side*(.586+.243*d),y-.218*side),(x1+side*.586,y)]
                    line(BLUE if t==0 else FAWN,*uv,.066,.084,.961)
        for y in (-37.47,62.53):
            v=y if side<0 else -y
            line(CHALK,(side*r,v),(side*ro,v),.107,.0685)
            for i in range(8):
                x1=side*(r+.61+i*L)
                line(CHALK,(x1,v),(x1,v+(.238 if y<0 else -.216)*side),.062,.0686)
        for y in (-b+.03,b-2.971):line(CHALK,(r*side,y),(ro*side,y),.071,.084,.868)
    # Draw the curves with the same anchor as both straight lines.
    for s in (-1,1):
        with at(a=pi if s<0 else 0):
            disk(SKIN,0,b,ro+1.63,.061,n=148,a=0,b=pi)
            # A flush stone kerb continues around the two semicircles.
            # Leave the rubber run-outs at the ends of the straight uncut.
            rim=arcpoints(0,b,ro+1.63,0,pi,148)
            edge=arcpoints(0,b,ro+1.824,0,pi,148)
            for j,(p,q) in enumerate(zip(rim,rim[1:])):
                u=abs((p[0]+q[0])*.5);v=(p[1]+q[1])*.5
                if r-1.08<u<ro+1.109 and v<b+29.84:continue
                p1,q1=edge[j:j+2]
                face('路边',[(*p[:2],.062),(*q[:2],.062),(*q1[:2],.062),(*p1[:2],.062)],
                     uvrect(.68,.117),.948 if j%2 else .918)
                wall('路边',*q1[:2],*p1[:2],-.022,.084,.81)
            for j in range(25):
                lo=(ro+1.621)*j/25
                hi=(ro+1.621)*(j+1)/25
                span=sqrt((ro+1.621)**2-((lo+hi)/2)**2)
                step(0,b+(lo+hi)/2,span*2,hi-lo+.016,.061)
            for i in range(9):
                rad=r+L*i
                xcut=(.051 if i>0 and i<8 else .056)*.5
                def point(angle,d=0,z=.0658):
                    return ((rad+d)*cos(angle),b+(rad+d)*sin(angle),z)
                for j in range(182):
                    a0,a1=j*pi/182,(j+1)*pi/182
                    x,y,_=point(.5*(a0+a1))
                    if x< -36.454 and 62.34<y<64.977:continue
                    fade=.689 if abs(x)>r-.12 and y>44.7 else .916
                    face(CHALK,[point(a0,-xcut),point(a1,-xcut),point(a1,xcut),point(a0,xcut)],
                         uvrect((a1-a0)*rad/3.777,.019),fade)
            for i in range(1,8):
                # Offset to the measuring line for each lane on the bend.
                for m in (1,2):
                    ang=(i*L-.10)*pi*m/(r+L*i+.20)
                    def pt(u):return u*cos(ang),b+u*sin(ang)
                    tag=CHALK if m==1 else OLD
                    line(tag,pt(r+i*L),pt(r+(i+1)*L),.078,.085,.93)
                    if m==1:line(FAWN,pt(r+i*L+.263),pt(r+i*L+.658),.063,.088)
            for rad,k,w,z in ((r-.196,INSET,.288,.071),(r-.168,LIP,.143,.082)):
                ring(k,0,b,rad,w,z,0,pi,174,.967)
                line(k,(rad,-b),(rad,b),w,z,.946)
            for j in range(59):
                a=pi*(j+.5)/59
                with at((r-.178)*cos(a),b+(r-.178)*sin(a),0,a):
                    rect(INSET,0,.0,.179,.018,.084)
            for j in range(80):
                rect(INSET,r-.174,-b+(j+.5)*(2*b/80),.144,.054,.084)
            for j in range(8):
                u=r+(j+.5)*L
                tag=f'跑道 {j+1}'
                if tag not in signs:
                    signs[tag]=[f'lane{j+1}.png',str(j+1),'white','hei',.73]
                    mat(tag,'f7f4e8',f'lane{j+1}.png',1,.872,clip=.43,kind='paint')
                rect(tag,-u,63.854,.824,1.529,.0691,.953,uvrect())
    throw_sectors()

def throw_sectors():
    # Two fan-shaped throwing areas in the north bend. The feet and the
    # dark board face into the field; the wedges stop before the grass strip.
    for x,y,a,r,number in ((24.011,-64.484,pi-.133,21.139,5),(-28.752,-55.78,-.357,20.848,3)):
        with at(x,y,0,a):
            q=.3154
            arc=arcpoints(0,0,r,-q,q,28,.069)
            for p,t in zip(arc,arc[1:]):
                face(TURQUOISE,[(0,0,.069),t,p],[(u/3.39,-v/3.39) for u,v,z in [(0,0,.069),t,p]],.939)
            for f in (-1,1):
                e=(r*cos(q),f*r*sin(q))
                line(OLD,(0,0),e,.046,.082,.976)
            ring(OLD,0,0,r,.041,.079,-q,q,36,.871)
            disk(TURQUOISE,0,0,1.109,.074,.862)
            ring(LIP,0,0,1.073,.072,.086,n=48)
            for j in range(15):
                u,v=arcpoints(0,0,1.094,-.606+j*.081,-.606+(j+1)*.081,1)
                beam('檐口',u,v,.113,.073,.093)
            for f in (-1,1):
                line(LIP,(-.012,.853*f),(-.012,1.657*f),.041,.087,.92)
            with at(14.968,.073,.082,pi/2):
                rect('跑道 '+str(number),0,0,1.46,2.411,0,.78,uvrect())
        if x>0:
            ring(OLD,x-16.683,y-3.84,8.544,.056,.083,-pi*.7,-pi*.138,48,.769)
    rect('跑道 4',.194,-68.8,1.338,2.279,.085,.84,uvrect())
    rect('跑道 6',29.71,-55.803,1.293,2.281,.084,.622,uvrect())

def pitch():
    # Painted, slightly worn synthetic turf with a continuous UV projection.
    # Clip the four corner returns to the drain instead of covering lane one.
    limit=54.652;full=35.958
    def span(v):
        return min(full,sqrt(36.164**2-max(0.,abs(v)-HALF)**2))
    def pos(u,v,z=.102):return (u*span(v),v,z)
    def colour(i,u,v):
        goal=exp(-.036*u*u-.064*(abs(v)-49.31)**2)
        mid=exp(-.0069*u*u-.0039*v*v)
        centre=exp(-.0125*u*u-.047*v*v)
        s=.947-.076*(i%2)
        t=.044*sin(.347*u+.154*v)*cos(.414*v-.167*u)
        t+=.024*sin(.121*u-.329*v)*sin(.429*u+.783*v)
        t+=.021*cos(u*1.083+v*.026)+.019*cos(u*.0464-v*.924)
        # Irregular worn circles near the goals and centre spot.
        abrasion=max(0,sin(u*.76+v*.21)*sin(v*.87-u*.098))
        s+=t-.091*goal-.032*mid-.047*centre-abrasion*(.022+.148*goal+.082*mid)
        return (s+.149*goal+.074*centre+.029*abrasion,s*.991,s-.054*goal)
    vsteps=sorted(set([-limit,limit,-52.5,52.5,-HALF,HALF]+[d*(HALF+j*.471) for d in (-1,1) for j in range(27)]
                       +[round(105*i/54-52.5,6) for i in range(55)]))
    for j,(v0,v1) in enumerate(zip(vsteps,vsteps[1:])):
        if v1-v0<.004:continue
        for i in range(32):
            u0=-1+i/16;u1=u0+1/16
            pts=[pos(u0,v1),pos(u1,v1),pos(u1,v0),pos(u0,v0)]
            tone=int((v0*.5+v1*.5+52.501)*18/105)
            cols=[colour(tone,x,y) for x,y,_ in pts]
            face(FIELD,pts,[(x/3.27,-y/3.27) for x,y,_ in pts],cols=cols)
        step(0,(v0+v1)*.5,2*span((v0+v1)*.5),v1-v0+.006,.102)
        for s in (-1,1):
            x1=s*span(v0);x2=s*span(v1)
            wall(FIELD,x1,v0,x2,v1,.055,.046,.78)
    for v in (-limit,limit):wall(FIELD,-span(v),v,span(v),v,.053,.049,.838)

def climbing_frames():
    # The aerial view resolves two short sets of vertical ladder bars.
    with group('23  北弯道 · 肋木和落地区',SPORT):
        for u,v,theta in [(349.86,353.79,.02),(472.83,354.24,-.066)]:
            with at(*P(u,v,.0),theta):
                rect('透水砖',0,0,4.97,2.217,.032,.874)
                for s in (-1,1):rect('路边',0,.994*s,4.96,.092,.034,.82)
                for i in range(4):
                    x=-1.575+i*1.05
                    col('运动场 · 肋木蓝',x,0,.024,.049,2.496,10)
                    col('磁白',x,0,.027,.055,.54,10,.877)
                    col('磁白',x,0,2.461,.061,.071,10)
                    col('铝',x,0,.039,.111,.069,9,.74)
                for i in range(3):
                    x=-1.56+i*1.05
                    for z in seql(.296,2.289,9):
                        tube('磁白',(x,.029,z),(x+1.049,.029,z),.019,N=8)
                    tube('运动场 · 肋木蓝',(x,0,2.446),(x+1.05,0,2.446),.032,N=8)
                    for j in range(2):
                        tube('铝',(x+.097+j*.805,.0,2.355),(x+.097+j*.805,.292,2.434),.026,N=8)
                    tube('铝',(x+.096,.29,2.433),(x+.901,.29,2.433),.019,N=8,caps=True)
                hitline((-1.596,0),(1.596,0),.111,'fence')

def perimeter():
    climbing_frames()
    # Upright net panels separated by three open crossings. The west
    # apron stays open at the stair entrances beneath the spectator stands.
    with group('23  东侧场网与跑道出入口',SPORT):
        for z1,z2 in [(355,460),(470,517),(541,657),(668,697)]:
            y1=Y(z1);length=(z2-z1)*S;x=X(519.68)
            n=round(length/3.218);height=3.212
            with at(x,y1,0,pi/2):
                for h in (.231,1.733,3.234):
                    box(POST,length*.5,0,h,length,.061,.072)
                wall(MESH,0,0,length,0,.239,3.034,uv=uvrect(length/1.176,3.034/1.176))
                for i in range(n+1):
                    xp=length*i/n
                    end=i in (0,n)
                    box(POST,xp,0,.027,.141 if end else .079,.131 if end else .094,height+.116)
                    box(DARK,xp,0,.026,.239,.241,.323)
                    box(POST,xp,0,3.337,.147 if end else .11,.147 if end else .115,.069)
                    for h in (.378,1.08,2.371,3.098):
                        box('支架',xp,.059,h,.173,.022,.032,.744)
                        box('支架',xp,-.055,h,.166,.024,.033,.753)
                    if i<n and i%2==0:
                        # Small pale fence notices; no invented text.
                        m=xp+.5*length/n
                        box('檐口',m,.024,1.179,1.094,.046,.817,.938,base=True)
                        for s in (-1,1):
                            with at(m,.024,0,pi if s==-1 else 0):
                                box('铝',0,.036,1.153,1.141,.028,.052)
                                box('铝',0,.036,2.,1.141,.028,.041)
                                wall(f'场网 · 图解{(i//2+z1)%3}',-.526,.053,.526,.053,1.22,.749,.963,uvrect())
                                for u in (-.528,.528):
                                    box('铝',u,.055,1.181,.027,.018,.832,.921)
                                    for v in (1.242,1.951):
                                        box(DARK,u,.069,v,.026,.013,.026)
                    if end:
                        for h in (1.04,2.87):
                            col('铝',xp+(.098 if i==0 else -.098),-.063,h,.046,.203,9,.74)
                hitline((0,0),(length,0),.154,'fence')
        for y in (518,540):
            block('基石',518.5,y-.4,519.5,y+.4,.0,.57)
            solid(X(519),Y(y),.48,.42)
        for v0,v1 in ((380.3,459.54),(469.731,517),(541,657.149),(668.22,689.14)):
            flat('透水砖',515.294,v0,521.146,v1,.073,.975)
            line('路边',P(515.291,v0),P(515.291,v1),.089,.074)
        for a,b in ((460.,470.),(517.,541.),(657.,668.)):
            flat('铺地',515.28,a,528.88,b,.074)
            for x1 in (515.43,519.38):line('路边',P(x1,a),P(x1,b),.049,.075)
        for v in seql(381.8,686.9,14):
            place('沿道 · 雨水箅子',*P(515.741,v,.043))
        for y in seql(382,685,26):
            place('沿道 · 雨水箅子',*P(312.32,y,.006),pi/2,(1.22,.921,1.08))
        flat('铺地',302.76,378.82,315.837,688.03,.036,.969)
        for x in (307.137,314.27):
            line('路边',P(x,378.91),P(x,687.97),.061,.038,.953)
