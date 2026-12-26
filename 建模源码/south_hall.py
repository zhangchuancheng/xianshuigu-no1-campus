"""32 号。按操场向南视角识别西段玻璃屏、侧墙竖缝和东段陶色立柱。
西段比东段高。分格、层高及被树冠遮住的门窗只用于表达外观，楼名和功能待核。
"""
from finishes import *
from porches import glazed_entry,stoop
import random

TERRA=mat('南侧楼 · 陶色饰面','bd826b','grey_plaster.jpg',4.219,.713,norm=.174)
COPPER=mat('南侧楼 · 赤陶肋','ac6852','grey_plaster.jpg',2.615,.699,norm=.131)
LINTEL=mat('南侧楼 · 陶板压顶','d79b7c','chalk.jpg',2.91,.538)
DARK=mat('南侧楼 · 横向带板','383d40','grey_plaster.jpg',3.16,.6,.072)
FRAME=mat('南侧楼 · 氟碳铝','433e38','chalk.jpg',1.883,.353,.461)
PANE=mat('南侧楼 · 幕墙','42606c',rough=.221,metal=.302,kind='glass')
BRONZE=mat('南侧楼 · 烟灰玻璃','364049',rough=.311,metal=.226,kind='glass')
STONE=mat('南侧楼 · 勒脚','65584f','granite.jpg',1.91,.619)
ROOF=mat('南侧楼 · 屋面','60615d','grey_plaster.jpg',4.78,.815,norm=.28)
SKY=mat('南侧楼 · 天窗','627f7f','chalk.jpg',4.21,.263,.193,kind='glass')
WARM=mat('南侧楼 · 侧楼砂岩','ddd1bd','grey_plaster.jpg',4.06,.729,norm=.228)
GAP=mat('南侧楼 · 阴角','62493e',rough=.728)

def shell(w,d,h,coat=TERRA):
    # A recessed structural core and high copings carry the outer cladding.
    box(coat,0,0,.012,w,d,h-.012,grad=.78)
    box(STONE,0,0,.017,w+.091,d+.091,.674,grad=.705)
    box(ROOF,0,0,h,w+.093,d+.093,.118)
    solid(0,0,w+.091,d+.091)
    for s in (-1,1):
        for a in (0,pi/2):
            b,l=(d,w) if not a else (w,d)
            with at(a=a):
                box(coat,0,s*(b*.5-.081),h-.128,l,.179,.687)
                box(FRAME,0,s*(b*.5-.081),h+.551,l+.132,.305,.066,base=True)
                box(LINTEL if coat==TERRA else WARM,0,s*(b*.5+.027),h-.423,l+.099,.098,.148,base=True)
                box(STONE,0,s*(b*.5+.038),.671,l+.122,.109,.061)
    for x in seql(1.051-w/2,w/2-1.051,max(2,round(w/1.071))):
        line(DARK,(x,-d/2+.12),(x,d/2-.12),.026,h+.123,.927)
    for v in seql(-d/2+.626,d/2-.626,6):
        line(ROOF,(-w/2+.127,v),(w/2-.127,v),.047,h+.129,.691)
    for s in (-1,1):
        for t in (-1,1):
            x=s*(w/2-.672);y=t*(d/2-.684)
            box(STONE,x,y,h+.121,.416,.539,.032)
            for i in range(5):box(FRAME,x-.131+.065*i,y,h+.153,.031,.446,.018)

def curtain(span,h,n,rows,shade,seed,skirt=1.053):
    g=random.Random(seed)
    usable=h-skirt
    bay=span/n;rise=usable/rows
    box(DARK,0,.027,skirt,span,.047,usable)
    for i in range(n):
        x=-span*.5+bay*(i+.5)
        for j in range(rows):
            z=skirt+j*rise;r=g.random()
            low=rise*(.193 if j>0 else .029)
            t=.779+g.uniform(.012,.19)+.021*j
            if r<.127:t*=.741
            key=PANE if r>.31 else BRONZE
            wall(key,x-bay/2,.104,x+bay/2,.104,z+low,rise-low,t,
                 cols=(.808*t,.808*t,t,t))
            if j:
                box(FRAME,x,.134,z+low-.029,bay,.059,.058)
                box(DARK,x,.097,z,bay-.036,.052,low-.041,.912+.073*(i%2))
            if shade or r>.88:box(FRAME,x,.141,z+rise*.733,bay,.053,.043)
    for j in range(rows+1):
        z=skirt+j*rise
        box(FRAME,0,.151,z-.048,span+.084,.127,.095,base=True)
        box('支架',0,.206,z+.016,span+.063,.041,.014,.701)
    for x in seql(-span*.5,span*.5,n+1):
        box(FRAME,x,.183,skirt-.078,.087,.162,usable+.104,base=True)
        box('支架',x,.266,skirt+.003,.048,.019,usable-.063,.726)
    box(STONE,0,.141,skirt-.093,span+.173,.314,.098)

def wall_slot(x,z,w,h,total,splits=5,wide=False):
    # Deep black joints between the vertical bands, visible from the track.
    wall(BRONZE,x-w/2,.052,x+w/2,.052,z,h,.716 if not wide else .894)
    for s in (-1,1):
        box(GAP,x+s*(w*.5+.036),.113,z-.061,.083,.201,h+.131)
        box(TERRA,x+s*(w*.5+.141),.158,z-.092,.148,.327,h+.184,base=True)
        if wide:box(FRAME,x+s*w*.166,.146,z,.038,.109,h)
    for i in range(splits+1):
        box(FRAME,x,.154,z+h*i/splits,w,.181,.105)
        if 0<i<splits:box(DARK,x,.074,z+h*i/splits-.415,w-.039,.057,.376)
    box(STONE,x,.158,z-.164,w+.364,.416,.112,base=True)
    if total>z+h+.21:box(LINTEL,x,.135,z+h+.074,w+.286,.32,.116,base=True)

def west():
    w=(414.03-376.29)*S;d=(786.84-727.94)*S;h=21.836
    with group('32  西段 · 陶板框与玻璃幕墙',ACA,*P(395.16,757.39)):
        shell(w,d,h)
        with at(0,-d*.5,0,pi):
            # The tall curtain wall reads as one unbroken dark screen from the field.
            curtain(w-2.394,h-.673,12,5,True,542)
            for s in (-1,1):
                x=s*(w*.5-.569)
                box(TERRA,x,.376,.079,1.173,.79,h+.406,grad=.756)
                box(LINTEL,x-s*.556,.781,.677,.074,.099,h-.364)
                box(STONE,x,.401,.011,1.192,.828,.742)
                solid(x,.422,1.217,.804)
                for z in seql(1.071,h-.932,22):
                    box(GAP,x,.778,z,1.148,.019,.012,.716)
            box(TERRA,0,.326,h-.653,w-.842,.79,1.153,base=True)
            box(LINTEL,0,.728,h+.393,w+.016,.181,.168,base=True)
            box(GAP,0,.414,h-.658,w-2.28,.523,.057,base=True)
        with at(-w*.5,0,0,pi/2):
            for x in seql(-8.703,8.703,9):
                wall_slot(x,2.478,.858,h-3.696,h,5)
            for z in seql(1.086,h-.85,22):
                box(GAP,0,.006,z,d-.018,.017,.014,.799)
            for x in seql(-d/2+.583,d/2-.583,16):
                box(GAP,x,.007,.752,.01,.018,h-.887,.708)
        with at(0,d*.5):
            curtain(w-2.611,h-.896,10,5,False,862)
            for s in (-1,1):
                box(TERRA,s*(w*.5-.556),.227,.667,1.107,.486,h-.098)
                solid(s*(w*.5-.556),.251,1.17,.504)
        with at(w*.5,0,0,-pi/2):
            for x in seql(-8.691,8.691,7):
                box(GAP,x,.036,18.662,.029,.079,3.183)
        for x in (-6.051,4.299):
            for v in (-8.822,7.665):
                col(FRAME,x,v,h+.118,.121,.527,14)
                col('支架',x,v,h+.643,.197,.071,14,r2=.159)

def lantern():
    # One continuous longitudinal light, glazed on both sides of a low ridge.
    n=34;span=34.416;w=3.341
    box(DARK,0,0,0,span+.151,w+.206,.328)
    for s in (-1,1):
        for i in range(n):
            a=span*(i/n-.5);b=a+span/n
            p=(a,w*.5*s,.321);q=(b,w*.5*s,.321);u=(a,0,.812);v=(b,0,.812)
            surface=[p,q,v,u] if s>0 else [u,v,q,p]
            face(SKY,surface,t=.856+.109*cos(i*.873+s*.372))
            tube(FRAME,p,u,.029,N=6)
            tube('门厅铝',p,q,.034,N=6)
            if i==n-1:tube(FRAME,q,v,.036,N=6)
        tube(FRAME,(-span*.5,0,.812),(span*.5,0,.812),.082,N=7)
        x=span*s*.5
        face(DARK,[(x,-w*.5,.321),(x,0,.812),(x,w*.5,.321)])
    for i in (-1,1):
        for x in seql(-span/2,span/2,9):
            box(FRAME,x,i*(w*.5+.157),.034,.194,.251,.239)

def east():
    # The east end steps down twice. Keep the visible roof returns separate
    # so a later identification or photo can change them without touching C.
    w=(483.39-413.91)*S;d=(784.35-731.78)*S;h=19.739
    with group('32  东段 · 操场一侧连续竖肋',ACA,*P(448.65,758.065)):
        shell(w,d,h)
        with at(1.517,-d*.5,0,pi):
            # A lighter projecting eyebrow along the whole north-facing band.
            span=30.086;step0=span/14
            curtain(span,h-.506,28,5,False,904,.919)
            for i in range(15):
                a=(i-7)*step0
                box(COPPER,a,.464,.337,.471,.983,h-.534,.935+.043*cos(i*.47),grad=.756)
                box(LINTEL,a,.938,.711,.322,.041,h-.989,.928+.059*sin(i*.821))
                solid(a,.52,.517,.961)
                box(STONE,a,.48,.019,.534,1.019,.624)
                for z in seql(.799,h-.483,15):
                    box(GAP,a,.964,z,.434,.017,.014,.861)
            box(TERRA,0,.441,h-.311,span+.61,1.309,.772,base=True)
            box(LINTEL,0,.604,h+.445,span+.783,1.734,.173,base=True)
            box(FRAME,0,.604,h+.619,span+.819,1.76,.089,base=True)
            box(STONE,0,.741,h-.348,span+.621,.697,.046,base=True)
            solid(0,.184,span+.38,.342)
        # Recess between main masses. The broad screen is readable even at
        # low resolution from the middle of the pitch.
        with at(-w*.5+1.472,-d*.5-.033,0,pi):
            wall(BRONZE,-1.223,.128,1.217,.128,.749,h-1.539)
            for z in seql(1.17,h-1.,6):
                box(FRAME,0,.148,z,2.621,.116,.133)
        with at(0,d*.5):
            for x in seql(-14.115,14.115,13):wall_slot(x,1.62,1.237,h-2.756,h,5,True)
        for x in (-13.282,13.194):
            for v in (6.466,10.239):
                box(STONE,x,v,h+.119,.964,1.089,.156)
                col(FRAME,x,v,h+.269,.25,.433,17)
                col('支架',x,v,h+.691,.362,.103,18,r2=.306)
        # Upper southern return carries the east end of the roof light.
        with at(w*.5+3.983,6.276):
            shell(8.109,12.571,h-.124)
            with at(0,6.2855):
                for x in (-2.6,0,2.6):wall_slot(x,1.718,1.458,h-2.809,h,5,True)
            with at(4.0545,0,0,-pi/2):
                for x in (-4.714,-2.543,2.232,4.338):wall_slot(x,2.186,1.083,h-3.353,h)
        with at(w*.5+4.258,-6.547):
            shell(8.618,12.773,16.952,WARM)
            with at(0,-6.3865,0,pi):
                curtain(7.328,16.451,6,4,True,525)
                for z in (.849,8.659,16.522):
                    box(WARM,0,.196,z,8.683,.459,.557,base=True)
            with at(4.309,0,0,-pi/2):
                for x in (-4.923,-3.042,3.042,4.923):wall_slot(x,1.289,1.024,14.943,16.952,4)
        with at(w*.5+10.361,-1.472):
            shell(3.697,10.72,11.758,WARM)
            with at(1.8485,0,0,-pi/2):
                glazed_entry(0,.081,.334,4.714,3.417,6)
                stoop(0,0,6.129,2)
                box(WARM,0,.981,3.866,6.699,2.243,.234,base=True)
                for z in (4.762,8.377):
                    with at(0,0,z):curtain(8.572,2.828,6,1,False,861,.128)
        with at(3.196,.163,h+.131):lantern()
        # The oblique view sees a narrow junction beneath the roof strip.
        with at(w*.5,-.12):
            box(DARK,3.86,0,17.064,7.881,3.296,2.634)
            box(ROOF,3.857,0,19.691,7.878,3.328,.136)

def build():
    with assembly('32'):
        west()
        east()
