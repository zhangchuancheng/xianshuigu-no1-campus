"""南院。弧形柱廊、廊后小亭、广场花池及铺装。"""
from finishes import *
from layout import FEATURES
from grounds import rounded,polygon
import bronze

cream=mat('廊柱洞石','e0d2ba','granite.jpg',1.637,.69,.05,.268)
carved=mat('廊柱浮雕','eee1cc','granite.jpg',1.311,.638,.04,.219)
recess=mat('石柱阴刻','bda988','granite.jpg',1.54,.711,.036)
stone=mat('广场条石','d9cdb7','granite.jpg',1.813,.754,.036,.227)
inlay=mat('广场嵌花','966659','granite.jpg',1.047,.623,.034,.26)
flower=mat('月季','b72e3f',rough=.685,kind='bloom')
leaf=mat('月季叶','486035','veins.jpg',.342,.81,kind='bloom')
soil=mat('花圃','76604c','grass_path_2.jpg',1.09,.967,norm=.44)
R=13.046
A=.768

def scroll(x,y,z,rx,rz,s,side=1,thick=.017):
    pts=[]
    for i in range(21):
        a=1-i/20
        v=a*7.993
        pts.append((x+s*rx*cos(v)*a,y+.033*a,z+side*rz*sin(v)*a))
    chain(carved,pts,thick,5)
    oval(carved,x,y,z,.032,.028,.032,.952,7,4)
def detail_assets():
    with group('南院柱廊 · 檐口花饰',GREEN,asset=True,detail='fitting'):
        for s in (-1,1):
            for side in (-1,1):
                scroll(.181*s,.018,.186*side,.119,.119,s,side)
                stem=[(s*.016,.012,.021*side),(s*.076,.049,.217*side),
                      (s*.186,.063,.262*side),(s*.391,.023,.269*side)]
                chain(carved,stem,.024,5)
                for j in range(5):
                    a=.35+j*.28
                    x=.165+.192*cos(a);z=.059+.263*sin(a)
                    p=(x*s,.025,z*side)
                    u=((x+.067*cos(a))*s,.058,(z+.081*sin(a))*side)
                    tube(carved,p,u,.041,.009,6,.904+j*.018)
            scroll(.267*s,.02,0,.128,.072,s,1,.013)
        for i in range(10):
            a=tau*i/10
            tube(carved,(0,.051,0),(.124*cos(a),.062,.124*sin(a)),.016,.033,7,.98,True)
        oval(carved,0,.066,0,.078,.07,.078,1,10,5)
    with group('南院柱廊 · 角叶柱头',GREEN,asset=True,detail='fitting'):
        for tier in range(2):
            for j in range(10):
                with at(a=tau*(j+.5*tier)/10):
                    # Ribs open outwards through two overlapping whorls.
                    arc=[(.41,.005),(.435,.118),(.516,.216),(.597,.253),(.588,.205)]
                    rings=[]
                    for i,(y,z) in enumerate(arc):
                        yy=y-.049*(1-tier)
                        w=(.043,.099,.123,.089,.058)[i]
                        rings.append([((x-2)*w/2,yy+.019*(x%2),z+.186*tier+.022*(x%2)) for x in range(5)])
                    for p,q in zip(rings,rings[1:]):
                        for x in range(4):
                            face(carved,[p[x],p[x+1],q[x+1],q[x]],t=.809+.09*(x%2)+.052*tier)
                    for s in [-1,1]:
                        p=tuple(r[2+s] for r in rings)
                        chain(carved,p,.016,5)
        for j in range(4):
            with at(a=pi*j/2):
                for s in (-1,1):
                    scroll(s*.511,.513,.404,.122,.114,s,1,.029)
                for i in range(9):
                    a=i*pi/8
                    oval(cream,(i-4)*.119,.481+.012*sin(a),.498,.051,.049,.036,.96,7,4)
        col(cream,0,0,.376,.548,.103,24,.911,r2=.643)
    with group('南院柱廊 · 方形凹饰',GREEN,asset=True,detail='fitting'):
        box(recess,0,.018,-.223,.715,.059,.446)
        box(cream,0,.049,-.21,.675,.055,.417)
        box(carved,0,.069,-.17,.617,.058,.342)
        box(cream,0,.099,-.13,.51,.037,.263)
    with group('南院柱廊 · 柱身',GREEN,asset=True):
        box(cream,0,0,.551,1.18,1.18,.169)
        box(recess,0,0,.696,1.048,1.048,.074)
        box(cream,0,0,.757,1.044,1.044,.681)
        for j in range(4):
            with at(a=j*pi/2):
                for s in (-1,1):
                    box(carved,s*.394,.533,.797,.059,.065,.553,.968)
                    box(carved,0,.539,1.052+s*.247,.792,.05,.057,.958)
                box(cream,0,.526,.855,.683,.031,.389,.912)
        box(carved,0,0,1.396,1.148,1.148,.069,base=True)
        box(cream,0,0,1.465,1.241,1.241,.108,base=True)
        col(recess,0,0,1.57,.554,.046,36)
        for i,(h,r,b) in enumerate([(1.612,.57,.081),(1.69,.511,.031),(1.717,.531,.047),(1.757,.469,.056)]):
            col(carved if i%2==0 else cream,0,0,h,r,b,36)
        lo,hi=1.808,5.971
        for i in range(22):
            phi=i*tau/22
            def rib(j,h):
                a=phi+tau/22*(j/5)
                r=(.457-.037*((h-lo)/(hi-lo)))*(1-.082*sin(j*pi/5))
                return (r*cos(a),r*sin(a),h)
            for j in range(5):
                face(cream,[rib(j+1,lo),rib(j,lo),rib(j,hi),rib(j+1,hi)],
                     t=.962+.035*cos((j-2)*1.5))
        for j in range(3):col(carved,0,0,5.932+j*.049,.433+.048*(j%2),.049,36)
        col(cream,0,0,6.07,.399,.449,19,r2=.508)
        box(carved,0,0,6.545,1.24,1.24,.125,base=True)
        box(cream,0,0,6.667,1.331,1.331,.104,base=True)
    roses()

def roses():
    rng=random.Random(9421);b=rng.uniform
    for v in range(2):
        with group('南院 · 月季'+str(v),BUSH,asset=True,detail='bank'):
            for s in range(6):
                a=s*2.4+.133*b(-2,2)
                x,y=b(.074,.34)*cos(a),b(.071,.31)*sin(a)
                p=(0,0,0);q=(x,y,b(.27,.67))
                tube(leaf,p,q,.009,.004,5,.716)
                for j in range(7):
                    u=j*.11+.144
                    with at(*mixv(p,q,u),a+j*2.4):
                        w=b(.019,.041);l=b(.079,.15)
                        for side in (-1,1):
                            face(leaf,[(0,0,0),(l*.53,w*side,.025),(l,0,.061),(l*.45,0,.039)],
                                 [(0,.5),(.53,.5+.5*side),(1,.5),(.45,.5)],t=b(.64,1.09))
                with at(*q,a):
                    col(leaf,0,0,-.024,.007,.029,6,.91,r2=.026)
                    for j in range(11):
                        with at(a=j*2.4):
                            l=.031+j*.003;w=.021+j*.002
                            h=(.068-.004*j)*b(.82,1.23)
                            t=(1.,.89,.924) if v else (.881,.719,.652)
                            face(flower,[(0,0,0),(l*.571,-w,h*.813),(l,0,h),(l*.521,w,h*.9)],t=t)
                    oval('花心',0,0,.037,.015,.014,.012,.95,6,3)

def flower_ring():
    rng=random.Random(7746);b=rng.uniform
    r=6.087
    for j in range(4):
        a=j*pi/2+.286;e=(j+1)*pi/2-.286
        ring(soil,0,0,r,1.22,.273,a,e,n=24)
        for i in (-1,1):
            rr=r+.579*i
            ring(cream,0,0,rr,.149,.395,a,e,n=24)
            for side in (-1,1):
                pts=arcpoints(0,0,rr+.076*side,a,e,24)
                for v,w in zip(pts,pts[1:]):wall(cream,*v[:2],*w[:2],.174,.22,.942)
        for theta in [a,e]:
            with at(a=theta):
                box(cream,r,0,.174,1.306,.131,.227)
        for i in range(13):
            with at(a=mix(a,e,(i+.5)/13)):
                solid(r,0,1.181,.48,'hedge')
                place('花灌木0',r+b(-.235,.236),b(-.19,.19),.24,b(0,6),
                      (b(.54,.67),b(.45,.66),b(.37,.487)),(.707,.784,.719))
                place('南院 · 月季'+str((i+j)%2),r+b(-.334,.337),b(-.16,.18),.25,b(0,6),b(.637,1.161))
                if i%3==0:place('草坪簇2',r-.44,0,.284,b(0,6),.786)

def masonry(r,w,z,h,start,end,k,n=64,soffit=True):
    a=arcpoints(0,0,r-w*.5,start,end,n,z)
    b=arcpoints(0,0,r+w*.5,start,end,n,z)
    ring(k,0,0,r,w,z+h,start,end,n)
    for i in range(n):
        wall(k,*a[i][:2],*a[i+1][:2],z,h)
        wall(k,*b[i+1][:2],*b[i][:2],z,h,.952)
        if soffit:face(k,[a[i],b[i],b[i+1],a[i+1]],t=.923)
    wall(k,*b[0][:2],*a[0][:2],z,h,.963)
    wall(k,*a[-1][:2],*b[-1][:2],z,h,.963)

def arcade():
    end=pi-A
    for j in range(3):
        masonry(R,4.048-.543*j,.154+j*.135,.135,A-.09,end+.09,stone if j!=1 else cream,62,False)
        ring(recess,0,0,R-1.985+j*.271,.023,.291+j*.135,A-.09,end+.09,62)
    for a in seql(A-.084,end+.084,59):
        with at(R*cos(a),R*sin(a),0,a):
            for j in range(3):step(0,0,4.14-.536*j,.515,.289+j*.135)
    for i,a in enumerate(seql(A,end,8)):
        with at(R*cos(a),R*sin(a),0,a-pi*.5):
            place('南院柱廊 · 柱身')
            place('南院柱廊 · 角叶柱头',0,0,6.073)
            solid(0,0,1.23,1.23,'post')
    for h,w,dh,k in [(6.767,1.415,.109,carved),(6.876,1.277,.094,cream),
                     (6.97,1.174,.781,cream),(7.748,1.29,.065,recess),
                     (7.812,1.469,.111,carved),(7.922,1.637,.118,cream),(8.038,1.714,.056,'勒脚')]:
        masonry(R,w,h,dh,A-.059,end+.059,k)
    for i,a in enumerate(seql(A,end,29)):
        with at(R*cos(a),R*sin(a),0,a-pi/2):
            for s in (-1,1):
                name='南院柱廊 · 檐口花饰' if i%2==0 else '南院柱廊 · 方形凹饰'
                place(name,0,s*.58,7.352,0 if s>0 else pi,scale=(.91,1.,.929))

def plaza():
    detail_assets()
    with group('南院 · 圆形广场与弧形柱廊',GREEN,*P(*FEATURES['S1'][1:3])):
        disk('铺地',0,0,14.326,.171,n=96)
        rim=arcpoints(0,0,14.326,n=96)
        for a,b in zip(rim,rim[1:]):wall(stone,*b[:2],*a[:2],-.018,.189,.824)
        ring(stone,0,0,14.251,.146,.174,n=96,t=.97)
        for j in range(5):
            ring(inlay if j%2==1 else stone,0,0,7.04+.702*j,.226 if j%2 else .522,.176,n=102)
        for j in range(-8,9):
            y=1.58*j
            d=sqrt(max(0,13.26**2-y*y))
            line('阴缝',(-d,y),(d,y),.014,.177,.965)
            line('阴缝',(y,-d),(y,d),.014,.177,.944)
            for m in range(-8,9):
                r=hypot(j,m)*1.58
                if r<2.17 or r>12.84 or 5.02<r<10.28:continue
                with at(1.58*m,y,0,pi/4):rect(inlay if (j+m)%2 else stone,0,0,.373,.373,.181)
        for i in range(32):
            a=i*pi/16
            line('阴缝',(6.87*cos(a),6.87*sin(a)),(9.994*cos(a),9.994*sin(a)),.023,.179)
        for r in (2.14,4.86,10.37,12.31,14.24):
            ring(inlay,0,0,r,.057 if r<5 else .114,.187,n=102)
        disk(cream,0,0,2.034,.188,n=48)
        for i in range(-23,24):
            y=.595*i
            step(0,y,2*sqrt(max(.01,14.319**2-y*y)),.604,.174)
        flower_ring()
        arcade()
    bronze.monument()


def rear_portico():
    # A shorter rear walk, with small pyramidal caps visible between columns.
    with group('南院 · 石廊与小顶亭',GREEN,*P(*FEATURES['S4'][1:3])):
        polygon(rounded(0,0,16.527,4.658,.31),'铺地',.188)
        step(0,0,16.437,4.619,.188)
        for side in [-1,1]:
            box(cream,0,side*1.228,2.938,12.39,.312,.324,base=True)
            box(carved,0,side*1.228,2.958,12.39,.378,.063,base=True)
            for t in [-2.03,2.03]:
                box(cream,t,side*1.228,.17,.429,.429,2.779)
                box(carved,t,side*1.228,.171,.512,.512,.194)
                box(carved,t,side*1.228,2.799,.58,.58,.169,base=True)
                solid(t,side*1.228,.471,.471,'post')
        for x in seql(-4.31,4.31,16):
            box(carved,x,0,3.236,.167,3.816,.211,base=True)
            box(cream,x,0,3.426,.246,3.852,.043,base=True)
        for u in [-6.112,6.112]:
            with at(u,0):
                for j in range(4):
                    with at(a=j*pi/2):
                        x=y=1.514
                        box(cream,x,y,.18,.484,.484,2.963)
                        box(carved,x,y,.18,.581,.581,.167)
                        box(carved,x,y,.347,.519,.519,.073)
                        box(carved,x,y,2.81,.559,.559,.112,base=True)
                        box(cream,x,y,2.922,.673,.673,.137,base=True)
                        solid(x,y,.539,.539,'post')
                        box(cream,0,y,3.059,3.553,.411,.486,base=True)
                        box(recess,0,y,3.154,3.526,.435,.266,base=True)
                        for i in range(-2,3):place('南院柱廊 · 檐口花饰',i*.598,y+.207,3.281,scale=(.583,.51,.393))
                        if j==0:
                            box(cream,0,y,.184,2.68,.18,.09)
                            box(carved,0,y,.773,2.893,.277,.108,base=True)
                            for t in seql(-1.116,1.116,9):
                                col(cream,t,y,.263,.084,.164,9,r2=.063)
                                col(carved,t,y,.421,.093,.132,9,r2=.072)
                                col(cream,t,y,.553,.064,.226,9,r2=.081)
                            solid(0,y,2.692,.232,'post')
                box(carved,0,0,3.543,4.112,4.112,.159,base=True)
                with at(a=pi/4):
                    col(cream,0,0,3.697,2.982,1.35,4,r2=.233)
                    col(carved,0,0,5.035,.302,.108,4,r2=.144)
                for i in range(4):
                    with at(a=i*pi/2):
                        tube(carved,(2.09,2.09,3.732),(0,0,5.189),.049,.041,7)
        for i in range(15):
            if abs(i-7)<2:continue
            for s in [-1,1]:
                if s<0 and abs(i-7)>4:continue
                place('花灌木0',(i-7)*1.029,s*2.611,.074,i*.469,(.777,.65,.71))
