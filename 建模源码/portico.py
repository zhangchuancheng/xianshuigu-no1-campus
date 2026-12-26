"""东西向穿行的南北拱门。局部 +y 朝向校门，+x 朝北。"""
from finishes import *
import bicycle, east_front

joints=mat('拱门 · 柱脚青灰线','555e60','granite.jpg',1.04,.73)
barrel=mat('拱门 · 采光顶背板','89959c',rough=.57,metal=.131)
frame=mat('拱门 · 窗棂','283437',rough=.36,metal=.36)
teal=mat('拱门 · 青棚','286669',rough=.327,metal=.142,kind='glass')
fan=mat('拱门 · 扇形窗','51584f',rough=.235,metal=.197,kind='glass')
bollard=mat('拱门 · 花岗岩墩','a4a198','granite.jpg',.57,.76)
casing=mat('拱门 · 砂岩线脚','c6c0ae','chalk.jpg',2.12,.59)
banner=mat('南拱门 · 春季对联','ffffff','couplet.jpg',1,.881)
red=mat('拱门 · 赤色收口','982b31')
couplets=('蛟龙凌霄九万仞百日冲关六月报捷壮志贯苍穹','鲲鹏激水三千里十年磨剑一朝试锋豪气镇寰宇')

def fabric():
    # A newly typeset pair of vertical banners. The source photo is not used as a texture.
    import numpy as np
    from PIL import Image,ImageDraw,ImageFont
    w,h=300,2200
    u=np.arange(w*2)[None,:]/w%1
    v=np.arange(h)[:,None]/h
    dye=(np.sin(v*2.37+u*3.1)*.019+np.cos(u*48+np.sin(v*12))*.009
         -.099*(np.minimum(u,1-u)<.017)-.044*(v<.017)-.047*(v>.982))
    rv=np.random.default_rng(33353)
    cloth=rv.normal(0,2.22,(h,2*w,1))+(1+dye[:,:,None])*np.array([187,29,48])
    img=Image.fromarray(np.clip(cloth,0,255).astype('uint8'))
    font=ImageFont.truetype('C:/Windows/Fonts/STXINGKA.TTF',152)
    for i,txt in enumerate(couplets):
        x0=w*(i+.5)
        for j,c in enumerate(txt):
            y=h*(.024+.945*(j+.5)/len(txt))
            # The sign painter fills a wide rectangular strip with tightly spaced lines.
            glyph=Image.new('L',(198,198),0)
            g=ImageDraw.Draw(glyph)
            g.text((99,99),c,font=font,fill=255,anchor='mm')
            glyph=glyph.crop(glyph.getbbox())
            ow,oh=glyph.size
            rw=max(32,int(ow*1.084));rh=min(91,int(oh*.664))
            glyph=glyph.resize((rw,rh),Image.Resampling.LANCZOS)
            img.paste((252,240,223),(int(x0-rw/2),int(y-rh/2)),glyph)
    img.save(TEX/'couplet.jpg',quality=94,subsampling=0,optimize=True)

def placards(u,v,d):
    # Temporary exam banners are one removable object, separately from the masonry.
    with assembly('E2'),group('南拱门 · 春季对联（位置暂定）',ACA,*P(u,v),-pi/2):
        for j,x in enumerate((-3.453,3.453)):
            def vert(s,t):
                z=.83+t*5.869
                bow=sin(pi*t)**2
                y=d+.234+.012*(1+.85*sin(t*19+s*11)*sin(t*5.8+s))+.007*bow
                return (x+(s-.5)*.911+.004*cos(t*14+j),y,z+.009*sin(s*7.1+t*10))
            for a in range(9):
                for b in range(24):
                    s=a/9;t=b/24
                    face(banner,[vert(s,t),vert(s+1/9,t),vert(s+1/9,t+1/24),vert(s,t+1/24)],
                         uvrect(.492/9,.993/24,.004+j*.5+.492*s,.0035+t*.993))
            for s in (0,1):
                for t in (.018,.278,.526,.772,.981):
                    p=vert(s,t)
                    box(red,p[0],d+.239,p[2]-.019,.073,.026,.041)
                    tube('铝',(p[0],d+.251,p[2]),(p[0],d+.267,p[2]),.009,N=7,caps=True)
            for t in (.002,.994):
                chain(red,[vert(a/9,t) for a in range(10)],.013,5)
def abutment(x,y):
    box('灰泥',x,y,0,2.12,2.,6.984,grad=.824)
    # Three continuous lines, one per course. The finer cut higher up
    # separates concrete pours. All four faces have real depth.
    for z,h in ((.421,.096),(.979,.091),(1.532,.094),(5.493,.017)):
        box(joints,x,y,z,2.132,2.012,h)
    for k,z,w,d,h in ((casing,6.783,2.214,2.101,.182),
                      ('阴缝',6.961,2.293,2.166,.037),
                      ('檐口',6.996,2.478,2.322,.234),
                      (casing,7.229,2.063,1.973,.081),
                      ('磁白',7.31,1.947,1.893,.094)):
        box(k,x,y,z,w,d,h,base=True)
    solid(x,y,2.13,2.01)

def semicircle(r,y,c,n=32):
    return [(r*cos(a),y,c+r*sin(a)) for a in seql(0,pi,n+1)]
def bands(c,profile,k,rev=False):
    # Extruded classical moulding along a semicircular reveal.
    for (r0,y0),(r1,y1) in zip(profile,profile[1:]):
        pp=semicircle(r0,y0,c);qq=semicircle(r1,y1,c)
        for j in range(len(pp)-1):
            pts=[pp[j],qq[j],qq[j+1],pp[j+1]]
            face(k,pts[::-1] if rev else pts)
def arch_top(d,c,r,half):
    # Barrel ceiling is recessed from the front arch and framed on all four edges.
    a=semicircle(r,(d+.201),c);b=semicircle(r,-(d+.234),c)
    for v,pts in ((1,a),(-1,b)):
        for p,q in zip(pts,pts[1:]):
            ps=[q,p,(p[0],p[1],11.635),(q[0],q[1],11.635)]
            face('灰泥',ps if v>0 else ps[::-1])
    bands(c,[(r,(d+.201)),(r,(d-.357)),(r,-(d-.500)),(r,-(d+.234))],'石灰',True)
    # Smoked roof panels. The short exposed edges are part of the white soffit.
    sp=seql(-(d-.706),(d-.387),(8 if d<4 else 10))
    for j,(t0,t1) in enumerate(zip(sp,sp[1:])):
        near=semicircle(r-.027,t0,c)
        far=semicircle(r-.027,t1,c)
        for k in range(32):
            face(barrel,[near[k],far[k],far[k+1],near[k+1]],t=(.934,.962,.971,.932,.954)[(3*(k//4)+j)%5])
    for y in sp:
        chain(frame,semicircle(r-.037,y,c),.026,5)
    for u in range(9):
        a=u*pi/8
        x=(r-.041)*cos(a);z=c+(r-.041)*sin(a)
        tube(frame,(x,sp[0],z),(x,sp[-1],z),.029,N=6)
    # The moulding on the east face is stepped, with a separate projecting keystone.
    bands(c,[(r,(d+.177)),(r,(d+.276)),(r+.044,(d+.276)),(r+.044,(d+.341)),
             (r+.137,(d+.341)),(r+.137,(d+.387)),(r+.176,(d+.387)),(r+.19,(d+.337)),
             (r+.288,(d+.337)),(r+.288,(d+.421)),(r+.369,(d+.421)),(r+.369,(d+.186))],'檐口')
    for rp,rise in ((r+.09,(d+.343)),(r+.224,(d+.343)),(r+.338,(d+.430))):
        chain(casing,semicircle(rp,rise,c),.032,6)
    for side in (-1,1):
        box(casing,side*(r+.164),(d+.262),c-.024,.464,.417,.095,base=True)
    ks=[(-.149,c+r-.122),(.149,c+r-.122),(.237,c+r+.457),(-.237,c+r+.457)]
    face(casing,[(x,(d+.550),z) for x,z in ks])
    for (x,z),(u,v) in zip(ks,ks[1:]+ks[:1]):
        face(casing,[(x,(d+.170),z),(u,(d+.170),v),(u,(d+.550),v),(x,(d+.550),z)])
    box('檐口',0,(d+.388),c+r+.391,.541,.437,.079,base=True)
    # Half-moon window at the courtyard end, seen through the arch.
    y=-(d-.324)
    pts=semicircle(r-.111,y,c)
    for p,q in zip(pts,pts[1:]):face(fan,[(0,y,c),p,q])
    bands(c,[(r,-(d-.028)),(r-.131,-(d-.086)),(r-.131,-(d-.538)),(r,-(d-.560))],'石灰',True)
    for t in (-1,1):
        yy=y+t*.046
        for a in (pi/4,pi/2,pi*.75):
            tube(frame,(0,yy,c),((r-.11)*cos(a),yy,c+(r-.11)*sin(a)),.047,N=7)
        for r1 in (r-.159,(r-.121)*.475):
            chain(frame,semicircle(r1,yy,c),.049,6)
    # Slim railing on the outer, courtyard side of the fanlight.
    for x in seql(-2.069,2.069,19):
        box('铝',x,-(d+.162),7.162,.029,.043,1.092)
    box('铝',0,-(d+.163),8.253,4.167,.061,.042)
    for j in (-1,1):
        box('阴缝',j*.206,-(d+.250),c+r+.033,.024,.036,1.887)
    box('灰泥',0,-(d-.661),6.214,5.093,1.792,1.011,base=True)
    box('檐口',0,-(d+.208),7.183,4.865,.176,.063)
    # At each end a projecting double fascia is flanked by recessed pilasters.
    for s in (-1,1):
        yy=s*(d+.118)
        for x in (-3.459,3.459):
            box('灰泥',x,yy,7.335,1.477,.359,4.618)
            if s==-1:
                for off in (-.112,.112):box('阴缝',x+off,-(d+.305),7.334,.023,.023,4.325)
            box('檐口',x,yy,11.543,1.633,.497,.168,base=True)
        for z,width,depth,h in [(11.474,9.737,.89,.244),(11.70,9.993,1.047,.102),
                                (11.79,10.139,1.175,.159),(11.928,10.302,1.271,.213),
                                (12.131,10.331,1.372,.11)]:
            box('檐口',0,yy,z,width-.939,depth,h,base=True)
        box('灰泥',0,yy*.956,11.3,8.447,.756,.783)
    # Open light well over the barrel. Return walls and a water-resistant
    # raised curb separate the two flat roofs from the curved skylight.
    for sign in (-1,1):
        width=half-r+.017
        side=sign*(half+r)/2
        box('瓷砖',side,0,11.635,width,2*d+.21,.243)
        box('防水层',side,0,11.878,width-.157,2*d-.147,.069)
        box('檐口',sign*(r+.056),0,11.878,.141,2*d-.04,.159)
        box('檐口',0,sign*(d-.322),11.645,2*r+.022,.784,.31)
        pp=semicircle(r,sign*(d-.314),c)
        for p,q in zip(pp,pp[1:]):
            face('灰泥',[p,q,(q[0],q[1],11.657),(p[0],p[1],11.657)])
    for y0,y1 in zip(sp,sp[1:]):
        bands(c,[(r+.008,y0),(r+.008,y1)],barrel)
    for y in sp:chain(frame,semicircle(r+.014,y,c),.029,5)
    for u in range(1,8):
        a=u*pi/8
        x=(r+.019)*cos(a);z=c+(r+.019)*sin(a)
        tube(frame,(x,sp[0],z),(x,sp[-1],z),.026,N=6)

def side_door(length,north):
    # Local axis y points from a wing of the building into the portico.
    box('瓷砖',0,-.091,.011,length,.187,6.937)
    for z in (4.982,5.117):box('阴缝',0,.009,z,length-.116,.021,.021)
    box(red,0,.036,.036,length-.076,.067,.202)
    q=.763 if north else 1.
    for n,w,d in ((0,7.5,5.212*q),(1,7.067,4.885*q)):
        z=.044+n*.156
        box('基石',0,d/2,z,w,d,.156,grad=.786)
        box('路边',0,d/2,z+.117,w+.057,d+.047,.039)
        step(0,d/2,w,d,z+.156)
        if not n:
            for x in seql(-3.508,3.508,11):line('勒脚',(x,d-.38),(x,d),.009,z+.158,.873)
    rect('混凝土',0,2.404*q,7.027,4.786*q,.359,.792)
    for x in seql(-3.482,3.482,10):
        line('阴缝',(x,.066),(x,4.783*q),.009,.362)
    for y in seql(.126,4.756*q,8):
        line('阴缝',(-3.51,y),(3.51,y),.01,.362)
    box('塑钢',0,.038,.362,5.343,.143,3.113)
    for j in range(6):
        x=(j-2.5)*.855
        wall('深窗',x-.408,.122,x+.408,.122,.438,2.941,.804+j%2*.077)
        for z in (.576,2.774,3.351):box('支架',x,.163,z,.854,.054,.061)
        box(red,x,.189,1.539,.833,.013,.067)
        box('铝',x+.418,.16,.419,.046,.054,2.984)
    for s in (-1,1):
        box('铝',s*2.571,.146,.427,.045,.071,2.97)
        for z in (1.2,1.762):box('铝',s*.146,.237,z,.031,.131,.032)
        tube('铝',(s*.146,.293,1.2),(s*.146,.293,1.796),.024,N=9)
        # Buff Tuscan columns, square impost and round moulded foot.
        x=2.46*s;y=4.222*q
        col('灰泥',x,y,.403,.238,3.221,20,r2=.218)
        for z,rad,h,k in ((.358,.357,.094,casing),(.451,.31,.088,'檐口'),(.539,.281,.034,casing),
                           (.572,.266,.043,'磁白'),(3.337,.25,.061,'檐口'),(3.394,.251,.077,'灰泥'),
                           (3.462,.272,.052,'檐口'),(3.51,.331,.093,'灰泥')):
            col(k,x,y,z,rad,h,20)
        solid(x,y,.594,.594,'post')
        box('檐口',x,y,3.604,.726,.726,.193,base=True)
    box('檐口',0,2.523*q,3.776,6.469,5.102*q,.204,base=True)
    box(casing,0,2.534*q,3.966,6.502,5.164*q,.079,base=True)
    # Barrel shaped, segmented polycarbonate shelter with rolled steel seams.
    def roof(y,t):return (3.194*cos(t),y,4.041+1.689*sin(t))
    stops=seql(0,pi,32+1)
    for a,b in zip(stops,stops[1:]):
        face(teal,[roof(.011,a),roof(.011,b),roof(5.040*q,b),roof(5.040*q,a)],t=.91)
        face(teal,[(0,5.047*q,4.025),roof(5.047*q,a),roof(5.047*q,b)])
    for y in seql(.081,5.063*q,6):
        chain('铝',[roof(y,t) for t in stops],.024,5)
    for j in range(1,6):
        tube('铝',(0,5.076*q,4.042),roof(5.075*q,pi*j/6),.022,N=6)
    for a in (pi/4,pi/2,pi*.75):
        tube('铝',roof(0,a),roof(5.049*q,a),.021,N=5)
    box('支架',0,5.068*q,4.042,6.457,.068,.079)

def drum(x,y):
    outline=[(.048,.209),(.072,.242),(.129,.255),(.148,.242),(.161,.254),
             (.284,.268),(.417,.272),(.589,.26),(.617,.249),(.633,.242),
             (.645,.252),(.711,.246),(.744,.227)]
    for i,((z,r),(h,r2)) in enumerate(zip(outline,outline[1:])):
        col(bollard,x,y,z,r,h-z,24,.731 if i in (2,8) else .962,r2,False)
    disk(bollard,x,y,.227,.744,t=.976,n=24)
    solid(x,y,.539,.539,'post')
def arch(north):
    if bicycle.city not in meshes:
        for model in (bicycle.rear,bicycle.city):bicycle.body(model)
    n='北拱门' if north else '南拱门'
    u,v=east_front.NORTH if north else east_front.SOUTH
    # The south opening is deeper. Its inside edge runs well past the
    # west wall of the other wing. Keep widths and vertical sections independent.
    v0=east_front.COURTS[7 if north else 9][2]
    v1=east_front.COURTS[8 if north else 10][1]
    half=(v1-v0)*S*.5
    d=(east_front.EAST-u)*S-.201
    with group(n+' · 通行拱廊',ACA,*P(u,v),-pi/2):
        r=2.393;c=7.223
        for s in (-1,1):
            for t in (-1,1):
                abutment(s*(r+1.06),t*(d-.777))
            drum(s*1.396,d+.791)
            # Side walls are under the arch and continuous with the office buildings.
            box('瓷砖',s*(half+r)*.5,0,6.617,half-r,2*d,5.02,base=True)
            box('灰泥',s*3.455,0,6.457,2.137,2*d+.424,.541,base=True)
            for t in (-1,1):
                box('檐口',s*(half+4.475)/2,t*(d-.144),6.452,half-4.468,.674,.221,base=True)
                box('灰泥',s*(half+r)*.5,t*(d+.085),7.192,half-r,.226,4.443)
            with at(s*(half-.089),0,0,s*pi/2):side_door(2*d+.484,north)
            solid(s*(half-.021),0,.299,2*d+.484)
            box('铜',s*2.387,d-.508,1.994,.027,.442,.438)
            tube('老金',(s*2.364,d-.706,2.052),(s*2.364,d-.337,2.396),.015,N=6)
        bicycle.park(bicycle.rear,-1.998,.766-d,.048,-pi/2-.041,.985)
        if not north:
            bicycle.park(bicycle.city,1.989,.947-d,.048,pi/2+.102,.864)
        arch_top(d,c,r,half)
        rect('混凝土',0,0,2*half+.026,2*d+8.73,.048,.905)
        step(0,0,2*half+.026,2*d+8.73,.048)
    if not north:placards(u,v,d)
