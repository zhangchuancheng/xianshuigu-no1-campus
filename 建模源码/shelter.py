"""A 楼前的重檐亭与校园小亭。亭身、飞檐、檐下彩画和坐凳按实景独立制作。"""
from finishes import *

mat('亭柱栗漆','4b302b','chalk.jpg',1.91,.45)
mat('池畔朱柱','a44436','chalk.jpg',2.14,.49)
mat('檐下墨绿','17403e','chalk.jpg',1.39,.65)
mat('檐下绛红','a84438','chalk.jpg',.884,.63)
mat('檐下群青','185d70','chalk.jpg',1.6,.632)
mat('设色石绿','3c866e',rough=.736)
mat('亭檐黑灰','434344','rock_boulder_dry.jpg',1.68,.671)
mat('亭檐铅灰','595752','chalk.jpg',.83,.60)
mat('髹漆木座','553c32','chalk.jpg',1.14,.517)
mat('石阶青砖','777977','granite.jpg',1.819,.773)
mat('檐心绢地','d7bb8b','chalk.jpg',1.396,.73)
mat('浅绿灰泥','486857','chalk.jpg',1.511,.695)

def pagoda_ridge(depth,flared=True):
    # The finial on the 2-tier pavilion is shaped like a tall inverted cup.
    profile=[(.227,.0),(.245,.047),(.245,.102),(.201,.135),(.178,.184),(.184,.212),
             (.147,.249),(.161,.29),(.244,.517),(.247,.637),(.206,.71),(.067,.744),(.018,.75)]
    for i,((ra,za),(rb,zb)) in enumerate(zip(profile,profile[1:])):
        col('亭檐铅灰' if i in (1,4,8) else '亭檐黑灰',0,0,depth+za,ra,zb-za,18,.949,r2=rb,caps=i in (0,10))
    if not flared:col('亭檐黑灰',0,0,depth+.737,.019,.247,8)

def roof(r,n,z,rise,rot=0,inner=.035,multi=False):
    # Inner radius is nonzero for the ring-shaped lower set of eaves.
    # The lines of tiles rise most at the hips. A second surface carries
    # the coloured rafters visible from the bench or the centre of the deck.
    for i in range(n):
        a,b=rot+i*tau/n,rot+(i+1)*tau/n
        def p(u,t,off=0.):
            rad=mix(inner,r,t)
            up=max(0.,1-t)**1.936*rise*.847+(1-t)*rise*.153
            up+=(.44 if multi else .535)*t**3.3*abs(u*2-1)**2.76
            return (rad*mix(cos(a),cos(b),u),rad*mix(sin(a),sin(b),u),z+up+off)
        cnt=max(12,2*round(r*sin(pi/n)/.196))
        spans=7 if multi else 11
        for j in range(cnt):
            u,v=j/cnt,(j+1)/cnt
            for k in range(spans):
                q,t=k/spans,(k+1)/spans
                face('檐瓦',[p(u,q),p(v,q),p(v,t),p(u,t)],uvrect(.194,.263,j*.194,k*.263),.917-.036*(j%3))
                if k>=2:
                    tube('亭檐铅灰',p(u,q,.02),p(u,t,.02),.018+.023*q,.018+.023*t,5,.92 if (k+j)%3 else .827)
                if k%2==0 and k+1<spans:
                    tube('亭檐黑灰',p(u,t,.004),p(v,t,.004),.0085,N=4,t=.82)
            x,y=p(u,1.,.023),p(u,1.017,-.023)
            tube('亭檐铅灰',x,y,.052,.063,8,.911,True)
            tube('亭檐黑灰',y,p(u,1.023,-.025),.048,.044,8,.743,True)
            # Vertical scalloped fascia and a second narrow stripe below it.
            for h0,h1,m in [(0,-.082,'亭檐黑灰'),(-.082,-.121,'亭柱栗漆'),(-.121,-.216,'檐下绛红')]:
                face(m,[p(u,1,h0),p(v,1,h0),p(v,1,h1),p(u,1,h1)],t=.865)
            if j%2==0:
                for k in range(5):
                    t,s=k/5,(k+1)/5
                    face('亭柱栗漆',[p(u,t,-.144),p(u,s,-.144),p(u+2/cnt,s,-.144),p(u+2/cnt,t,-.144)],t=.707)
                    tube('檐下墨绿',p(u,t,-.147),p(u,s,-.147),.053,.055,5)
                tube('浅绿灰泥',p(u,.948,-.149),p(u,.989,-.151),.063,.068,5,.878,True)
        for j in range(13):
            a0,b0=j/13,(j+1)/13
            tube('亭檐黑灰',p(0,a0,.061),p(0,b0,.061),.075+.018*a0,.075+.018*b0,7)
            tube('亭檐铅灰',p(0,a0,.145),p(0,b0,.145),.027,N=5,t=.827)
        # Swept tips like the silhouette in pictures 09 and 10.
        base=p(0,1.,.068)
        def hook(t):
            l=.246*t+.066*sin(pi*t)
            return add(base,(cos(a)*l,sin(a)*l,.097*t+.363*t**2.17))
        for j in range(6):
            q,t=j/6,(j+1)/6
            tube('亭檐黑灰',hook(q),hook(t),.121-.096*q,.121-.096*t,7,1,True)
        for u in (0,.038,.955):
            tube('亭柱栗漆',p(u,.43,-.476),p(u,.953,-.201),.091,.067,6)
    if not multi:pagoda_ridge(z+rise-.053,False)

def lattice(x,y,z,w,h,number=5):
    # Interlocking open right-angle fretwork, plus hanging corners.
    neck='亭柱栗漆'
    box(neck,x,y,z,w,.052,.033)
    box(neck,x,y,z+h-.035,w,.053,.035)
    for j in range(number):
        size=w/number
        centre=x-w*.5+size*(j+.5)
        for a,b in [(-.5,0),(.5,0)]:
            u=centre+a*size
            s=1 if a<0 else -1
            box(neck,u,y,z,.023,.032,h)
            box(neck,u+s*size*.15,y,z+.54*h,size*.302,.033,.023)
            box(neck,u+s*size*.296,y,z+.25*h,.023,.033,h*.318)
        box(neck,centre,y,z+h*.755,size*.387,.037,.026)
        box(neck,centre,y,z+.038,.024,.041,h*.724)
    for s in (-1,1):
        u=x+s*w*.5
        for j in range(3):
            size=.133*(3-j)
            z0=z-.105*(j+1)
            box(neck,u-s*size*.5,y,z0,size,.052,.042)
            box(neck,u-s*size,y,z0,.041,.048,.128)

def painted_beam(w,y,z,broad=True):
    box('檐下墨绿',0,y,z,w,.264,.379,base=True)
    for s in (-1,1):
        y1=y+.139*s
        for dz,h,m in [(.019,.028,'檐下绛红'),(.052,.031,'浅绿灰泥'),(.321,.026,'檐下群青'),(.354,.012,'老金')]:
            box(m,0,y1,z+dz,w,.027,h)
        box('檐下群青',0,y1,z+.085,w,.034,.222)
        for side in (-1,1):
            for j in range(3):
                x=side*(.224*w+.087*j)
                v=y1+s*.019
                for p in (-1,1):tube(('设色石绿','檐下绛红','檐下墨绿')[j],
                    (x-side*.095,v,z+.187),(x+side*.091,v,z+.187+p*.102),.033,N=5)
        if broad:
            # Approximate the small painted landscape cartouche with
            # individual mountain outlines rather than lettering.
            oval('老金',0,y1+s*.023,z+.192,w*.228,.026,.133,.833,24,6)
            oval('檐心绢地',0,y1+s*.034,z+.192,w*.218,.025,.121,.917,24,6)
            for j in range(3):
                v=y1+s*(.059+j*.004)
                u=(j-1)*w*.083
                pts=[(u-w*.089,v,z+.145),(u-w*.035,v,z+.212+.019*(j%2)),
                     (u+w*.007,v,z+.224+.043*(j%2)),(u+w*.107,v,z+.139)]
                face(['浅绿灰泥','设色石绿','檐下墨绿'][j],pts)
            box('檐下绛红',.114*w,y1+s*.063,z+.214,.041,.017,.041)
        else:box('浅绿灰泥',0,y1,z+.087,w*.698,.019,.221)

def seat(w,y,z):
    # Arms, a slightly tilted back and three separate seat boards.
    for x in (-.319*w,.319*w):
        box('亭柱栗漆',x,y-.064,z,.105,.277,.416)
        tube('髹漆木座',(x,y-.043,z+.325),(x,y+.134,z+1.026),.044,N=5)
        box('髹漆木座',x,y-.057,z+.35,.111,.508,.066)
    for j in range(3):
        box('髹漆木座',0,y-.281+j*.155,z+.396,w,.145,.063,.979-j*.046,base=True)
    for j in range(5):
        box('亭柱栗漆',0,y+.043+.026*j,z+.546+j*.104,w,.063,.065,.923,base=True)
    box('髹漆木座',0,y+.164,z+1.057,w+.039,.103,.047,base=True)
    solid(0,y-.081,w-.052,.446,'wall')

def double_pavilion(roof_end):
    # The aerial looks east from the sports grounds. This is the pavilion
    # on the classroom side of the avenue, west of the noticeboards.
    x,y=774.38,544.24
    with assembly('N10'),group('A 楼北庭 · 重檐六角亭',GREEN,*P(x,y)):
        R=1.918;n=6
        rot=pi/n
        for j in range(3):
            z=.118+j*.129
            rad=R+.614-.129*j
            with at(a=rot):col('基石' if j!=1 else '石阶青砖',0,0,z,rad,.128,n,.947)
        # A stepped arrival and a continuation into the open gallery.
        for j in range(3):
            d=2.152+(.651-.317*j)
            for s in (-1,1):
                box('石阶青砖',d,.848*s,.098,.35,.104,.166+j*.128)
            box('基石',d,0,.115,.361,1.658,.126+j*.132)
            box('檐口',d,0,.225+j*.132,.378,1.71,.027,base=True)
            step(d,0,.369,1.787,.252+j*.132)
        for u in seql(-1.935,1.935,18):
            # Hexagon with two edges normal to x.
            q=(R+.36)-abs(u)*.57735
            step(u,0,.234,2*q,.503)
        for i in range(n):
            a=rot+i*tau/n
            u,v=R*cos(a),R*sin(a)
            col('石阶青砖',u,v,.493,.218,.181,10)
            col('亭柱栗漆',u,v,.665,.147,3.051,18,r2=.136)
            for z,r,h,m in [(.635,.188,.066,'铜'),(.703,.156,.052,'亭柱栗漆'),(3.312,.166,.034,'檐下绛红'),(3.602,.206,.298,'檐下墨绿')]:
                col(m,u,v,z,r,h,12)
            solid(u,v,.356,.356,'post')
            with at(a=a+pi/n-pi/2):
                d=R*cos(pi/n)
                w=2*R*sin(pi/n)
                if i not in (2,5):seat(w-.178,d,.505)
                painted_beam(w,d,3.282)
                lattice(0,d,2.972,w-.102,.321,5)
                box('檐下绛红',0,d,3.657,w+.067,.314,.093,base=True)
            with at(a=a-pi/2):
                for dz,w,dy,m in [(3.703,.487,.0,'檐下墨绿'),(3.776,.649,.113,'檐下群青'),
                                  (3.853,.529,.253,'设色石绿'),(3.907,.679,.352,'檐下绛红')]:
                    box(m,0,R+dy,dz,w,.419,.118,base=True)
                for s in (-1,1):
                    tube('亭柱栗漆',(0,R,2.91),(s*.413,R-.254,3.32),.041,.063,6)
        with at(a=rot):col('亭柱栗漆',0,0,3.729,R+.171,.135,n,.71)
        roof(3.126,n,3.968,.982,rot,1.148,True)
        with at(a=rot):col('亭檐黑灰',0,0,4.79,1.196,.14,n)
        r=1.268
        for i in range(n):
            a=rot+i*tau/n
            col('亭柱栗漆',r*cos(a),r*sin(a),4.715,.118,1.236,12)
            with at(a=a+pi/n-pi/2):
                d=r*cos(pi/n)
                box('亭柱栗漆',0,d-.159,4.88,1.3,.054,.586,.457)
                lattice(0,d,4.924,1.161,.529,4)
                painted_beam(1.287,d,5.493,False)
                box('檐下绛红',0,d,5.865,1.44,.308,.146,base=True)
        with at(a=rot):col('亭柱栗漆',0,0,5.922,r+.183,.136,n)
        roof(2.557,n,6.043,1.476,rot)
    with assembly('N10'),group('A 楼北庭 · 亭后游廊',GREEN,*P(x,y)):
        dist0=1.879
        L=8.844
        y=1.058
        box('石阶青砖',-dist0-.5*L,0,.111,L,2.52,.336)
        box('基石',-dist0-.5*L,0,.446,L,2.546,.057,.918)
        step(-dist0-.5*L,0,L+.232,2.55,.502)
        for j in range(5):
            u=-dist0-L*j/4
            for s in (-1,1):
                col('石阶青砖',u,y*s,.501,.16,.136,12)
                col('亭柱栗漆',u,y*s,.619,.114,2.787,14)
                solid(u,y*s,.261,.261,'post')
                if j<4:
                    v=u-L/8
                    with at(v,0,0,0 if s>0 else pi):
                        if j!=1:seat(L/4-.167,y,.501)
                        lattice(0,y,2.623,L/4-.16,.357,5)
                        painted_beam(L/4,y,2.952)
        box('亭柱栗漆',-dist0-L*.5,0,3.27,L,2.277,.096,base=True)
        roof_end(-dist0-L*.5,0,L+.88,3.037,3.395,.862)
        for k in range(2):
            u=-dist0-L-.169-.337*k
            box('基石',u,0,.115,.355,2.43,.107+.132*(1-k))
            step(u,0,.355,2.43,.234+.131*(1-k))
