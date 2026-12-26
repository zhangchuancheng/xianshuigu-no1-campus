"""教学 A 区门前。北入口与宣传栏以学生第一视角和操场方向航拍为参考。"""
from finishes import *
import porches

mat('门楣氟碳板','e4e2df','chalk.jpg',4.43,.328,.266)
mat('走廊水刷石','b5aea2','granite.jpg',1.478,.614)
mat('入口地排','353a3c','chalk.jpg',.841,.608,.47)
mat('公告画面','ffffff','notice.jpg',1,.772)
mat('宣传栏管件','85786a','granite.jpg',1.873,.486,.281)
mat('栏顶铝板','a7b3ab','chalk.jpg',2.287,.411,.301)
mat('蓝色桶体','236294','chalk.jpg',1.473,.513)
mat('青色桶体','246e63','chalk.jpg',1.478,.539)

def paper():
    """Small illustrated paper panels, drawn from scratch. No student likenesses."""
    from PIL import Image,ImageDraw,ImageFont
    w=1280;h=522
    im=Image.new('RGB',(w,h*4),'#dcf2ec')
    r=random.Random(695)
    ink='#40585d'
    ff='C:/Windows/Fonts/'
    def font(size,f='msyh.ttc'):return ImageFont.truetype(ff+f,size)
    for i in range(4):
        panel=Image.new('RGB',(w,h))
        d=ImageDraw.Draw(panel)
        ac,light,accent=[('#267f89','#c5e2db','#d06840'),('#287ba2','#c2e0e7','#568d5d'),
                         ('#448572','#d3e4c3','#b2573b'),('#397390','#d7e5e3','#be763a')][i]
        c=tuple(int(light[j:j+2],16) for j in (1,3,5))
        for j in range(h):
            a=(j/h)**.8
            d.line([(0,j),(w,j)],fill=tuple(round(mix(t,246,a)) for t in c))
        d.rectangle([(13,12),(w-14,h-12)],outline=ac,width=2)
        d.polygon([(26,21),(286,21),(256,78),(26,78)],fill=ac)
        d.text((142,48),'咸水沽一中',fill='#f6f7e6',font=font(29,'simkai.ttf'),anchor='mm')
        d.line([(286,70),(1256,70)],fill=ac,width=3)
        d.text((661,38),['敦 品 励 学','校 园 剪 影','春 日 校 园','青 春 运 动 场'][i],fill=ac,
               font=font(45,'msyhbd.ttc'),anchor='mm')
        d.text((1245,46),'天津市咸水沽第一中学',fill=ac,font=font(19),anchor='rm')
        # Original schematic watercolour-style vignettes sit alongside
        # short, illegible print columns at the scale of a walk-by.
        def vignette(x,y,ww,hh,scene):
            small=Image.new('RGB',(ww,hh),'#cee5ef')
            b=ImageDraw.Draw(small)
            for m in range(3):
                u=r.randrange(ww);v=r.randrange(29)
                b.ellipse((u-31,v-6,u+29,v+10),fill='#ddebeb')
            b.rectangle((0,hh*.646,ww,hh),fill='#87a462')
            if scene==0 or scene==1:
                b.rectangle((ww*.05,hh*.28,ww*.967,hh*.766),fill='#fcf2da')
                for jj in range(4):
                    for kk in range(11):
                        u=ww*(.073+.081*kk);v=hh*(.316+.111*jj)
                        b.rectangle((u,v,u+ww*.059,v+hh*.066),fill='#507682')
                b.rectangle((ww*.423,hh*.166,ww*.604,hh*.79),fill='#f5edcf')
                for jj in range(4):
                    v=hh*(.257+.129*jj)
                    b.rectangle((ww*.461,v,ww*.56,v+hh*.09),fill='#466975')
                b.polygon([(ww*.36,hh),(ww*.65,hh),(ww*.55,hh*.781),(ww*.476,hh*.781)],fill='#dbccb3')
            elif scene==2:
                b.ellipse((ww*.05,hh*.476,ww*1.1,hh*1.26),fill='#7ca99b')
                b.line([(ww*.16,hh*.72),(ww*.32,hh*.532),(ww*.53,hh*.523),(ww*.7,hh*.706)],fill='#f7ead6',width=8)
            else:
                b.ellipse((ww*.04,hh*.45,ww*.962,hh*1.04),fill='#be7056')
                for j in range(3):
                    a=j*.031
                    b.ellipse((ww*(.04+a),hh*(.45+a),ww*(.962-a),hh*(1.04-a)),outline='#ead1b4',width=1)
                b.ellipse((ww*.154,hh*.541,ww*.848,hh*.937),fill='#7f9b65')
            for p in [-1,1]:
                u=ww*(.5+p*r.uniform(.335,.459));v=hh*.76
                b.line((u,v,u+p*7,v-hh*.493),fill='#78654b',width=4)
                colors=['#6d9053','#3b7562','#92a953'] if scene!=1 else ['#c88b8a','#ffd5cc','#edc2bc']
                for m in range(44):
                    x0=u+r.uniform(-23,23);y0=v-hh*.411+r.uniform(-28,20);rad=r.uniform(4.2,15.3)
                    b.ellipse((x0-rad,y0-rad,x0+rad,y0+rad),fill=r.choice(colors))
            panel.paste(small,(x,y))
            d.rectangle((x-2,y-2,x+ww+1,y+hh+1),outline='#fffce8',width=3)
        for j,x in enumerate([38,346,654,962]):
            y=99+r.randint(-7,8)
            d.rounded_rectangle((x-5,y-3,x+282,476),13,fill='#f2f4e6',outline='#a3c2b9',width=1)
            d.rounded_rectangle((x+9,y+5,x+137,y+24),6,fill=accent if j==i else ac)
            high=(j+i)%2==0
            if high:vignette(x+13,y+37,248,143,(i+j//2)%4)
            else:vignette(x+13,301,248,149,(j+2*i)%4)
            yy=y+201 if high else y+47
            for q in range(10):
                u=x+14+(19 if q%5==0 else 0)
                end=x+(r.randrange(105,239) if q%5==4 else 258)
                while u<end:
                    size=r.randint(4,17)
                    d.line((u,yy,min(u+size,end),yy),fill=r.choice([ink,ac,'#648087']),width=r.choice([1,2,2]))
                    u+=size+r.randint(1,4)
                yy+=15 if q!=4 else 23
        d.line((27,h-30,w-27,h-30),fill=ac,width=2)
        im.paste(panel,(0,i*h))
    im.save(TEX/'notice.jpg',quality=93,subsampling=0)

def canopy():
    # Clad fascia with rounded external corners, open centre and soffit spots.
    half=5.107;rad=1.176;d=3.656
    def outline(offset):
        p=[(-half-offset,-.068)]
        for s in (-1,1):
            for j in range(13):
                a=(pi-j*pi/24) if s<0 else (pi/2-j*pi/24)
                p.append((s*(half-rad)+(rad+offset)*cos(a),d-rad+(rad+offset)*sin(a)))
        p.append((half+offset,-.068))
        return p
    for off,z,height,k in [(.0,3.614,1.213,'门楣氟碳板'),(.036,3.567,.074,'檐口'),(.044,4.799,.09,'门楣氟碳板')]:
        ps=outline(off)
        for p,q in zip(ps,ps[1:]):
            wall(k,*p,*q,z,height,1.)
            if k=='门楣氟碳板' and z<4:
                for h in seql(z+.123,z+1.134,8):
                    tube('铝',(*p,h),(*q,h),.011,N=5,t=.672)
            face(k,[(0,.061,z),(*q,z),(*p,z)],t=.837)
            face(k,[(0,.061,z+height),(*p,z+height),(*q,z+height)])
    for i,ch in enumerate('教学A区'):
        sign(ch,.86,.793,(i-1.5)*1.358,d+.021,3.773,'gold',depth=.039)
    for x in (-3.338,-1.174,1.174,3.338):
        col('铝',x,2.358,3.548,.133,.044,16)
        disk('路灯',x,2.358,.109,3.546,n=12)
    for x in (-4.147,4.147):
        col('瓷砖',x,2.844,.409,.232,3.173,22)
        col('檐口',x,2.844,3.52,.28,.083,22)
        col('基石',x,2.844,.346,.26,.166,22,.896)
        solid(x,2.844,.476,.476)
    for x in (-1.364,1.364):
        box('瓷砖',x,.238,.051,.53,.543,3.58)
        box('走廊水刷石',x,.263,.192,.554,.567,.489)
        solid(x,.245,.567,.556)

def stair_core():
    # Rounded returns of the centre bay interrupt the rectangular outline of A.
    # Each wing of the landing has a different projection onto its courtyard.
    for mul_y,depth,rad in [(-1,1.994,.937),(1,.661,.412)]:
        with at(0,mul_y*6.485,0,pi if mul_y<0 else 0):
            half=4.651
            def outline(extra):
                p=[(-half-extra,-.037)]
                for sign in (-1,1):
                    for i in range(12):
                        a=(pi-i*pi/22) if sign<0 else (pi/2-i*pi/22)
                        p.append((sign*(half-rad)+(rad+extra)*cos(a),depth-rad+(rad+extra)*sin(a)))
                return p+[(half+extra,-.037)]
            for j,width in enumerate([2*(half-rad),2*(half-.34*rad),2*(half-.044*rad)]):
                d=depth-.238*j*rad
                solid(0,d/2,width,d)
            for material,z,h,w in [('瓷砖',.036,15.706,0),('勒脚',.012,.399,.04),
                                   ('阴缝',15.481,.132,.041),('檐口',15.604,.226,.14),
                                   ('瓷砖',15.827,.442,.021),('檐口',16.255,.089,.107)]:
                ps=outline(w)
                for p,q in zip(ps,ps[1:]):
                    wall(material,*p,*q,z,h,cols=(.839,.839,1.,1.) if z<.1 else None)
                    if material=='檐口':
                        beam(material,p,q,.224,z,h,base=True)
            ps=outline(.008)
            for p,q in zip(ps,ps[1:]):
                face('屋面沥青',[(0,-.082,15.971),(*p,15.971),(*q,15.971)],t=.872)
    rect('屋面沥青',0,0,8.991,13.101,15.97,.864)
    for s in (-1,1):
        box('瓷砖',s*4.586,0,15.775,.203,13.079,.481)
        box('檐口',s*4.593,0,16.253,.279,13.168,.09,base=True)
    # Shallow movement joints on the two narrow returns between the wings.
    for s in (-1,1):
        for t in (-1,1):
            box('灰泥',s*13.429,t*5.581,.421,.064,1.535,14.977,grad=.797)
            box('阴缝',s*13.467,t*4.848,.421,.023,.049,14.943)
            box('檐口',s*13.425,t*5.361,15.747,.227,2.392,.374,base=True)

def north_entry(glazing):
    # Origin at the front wall of the central risalit. Positive y is north.
    for s in (-1,1):
        for x in (7.244,11.117):
            for j in range(4):
                glazing(s*x,0,1.017+j*3.736,2.264,2.231)
            for v in seql(-1.083,1.083,15):
                box('铝',s*x+v,.181,1.03,.017,.018,2.216,.716)
            box('铝',s*x,.176,1.845,2.235,.031,.021)
        col('空调机身',s*12.925,.062,.26,.082,15.545,10)
    with at(0,1.997):north_porch(glazing)

def north_porch(glazing):
    for x in (-2.726,0,2.726):
        porches.glazed_entry(x,.077,.428,1.939,3.033,2,k='铝')
        # The vertical stair lights break at floor beams between levels.
        for j in range(3):
            z=4.816+j*3.617
            glazing(x,.033,z,1.304,3.124,'plain')
            for u in (-.779,.779):box('瓷砖',x+u,.048,z,.134,.201,3.103)
    porches.stoop(0,.021,10.816,steps=3,depth=3.543,tread=.399,rise=.134,k='走廊水刷石')
    canopy()
    # Segmented trench drain at the foot of the stairs.
    for k in range(11):
        with at(.896*(k-5),4.789):
            box('入口地排',0,0,.035,.878,.394,.046)
            for i in range(17):box('铝',(i-8)*.048,0,.081,.015,.342,.007,.71)
            for s in (-1,1):box('门厅铝',0,s*.188,.078,.873,.016,.016)
    for s in (-1,1):
        box('走廊水刷石',s*5.225,1.437,.424,.196,2.888,.261)
        box('台阶红石',s*5.225,1.437,.677,.239,2.919,.055)
        solid(s*5.225,1.437,.21,2.944)
        p=4.8*s
        box('暗框',p,.25,.674,.666,.08,.53,.879)
        for j in range(5):box('基石',p,.31,.745+.059*j,.521,.011,.014)
    box('铝',0,3.77,.132,10.971,.05,.051,.79)
    for i in range(5):
        box('阴缝',0,3.782+i*.012,.177,10.46,.006,.003)

def notice_assets():
    for i in range(4):
        with group('校内展板 · '+str(i),PATH,asset=True,detail='fitting'):
            w=3.708
            for x in (-1.937,1.937):
                col('宣传栏管件',x,0,.007,.084,2.601,14)
                col('门厅铝',x,0,.031,.132,.117,12)
                col('栏顶铝板',x,0,2.507,.122,.082,12)
                for s in (-1,1):tube('宣传栏管件',(x,0,2.125),(x,s*.354,2.567),.035,N=7)
            box('宣传栏管件',0,0,.739,w+.181,.176,1.606,base=True)
            for s in (-1,1):
                with at(a=pi if s<0 else 0):
                    # Four different illustrated layouts in a single image.
                    row=(i if s>0 else (i+1)%4)
                    wall('公告画面',-.5*w,.098,.5*w,.098,.798,1.486,.948,uvrect(.998,.249,.001,.7505-.25*row))
                    for z in (.744,2.296):box('铝',0,.102,z,w+.113,.069,.039,.864)
                    for x in (-1.879,1.879):box('铝',x,.103,.752,.028,.067,1.556)
                    for x in (-1.568,1.568):col('门厅铝',x,.124,1.531,.016,.073,6)
            for j in range(8):
                def over(k):
                    y=-.45+k*.1125
                    return y,2.624-.073*(y/.45)**2
                y0,z0=over(j);y1,z1=over(j+1)
                face('栏顶铝板',[(-2.148,y0,z0),(-2.148,y1,z1),(2.148,y1,z1),(2.148,y0,z0)])
                for u in (-2.148,2.148):tube('铝',(u,y0,z0),(u,y1,z1),.032,N=7)
            for v in (-.447,.447):box('宣传栏管件',0,v,2.513,4.351,.046,.063)
    for i,k in enumerate(('蓝色桶体','青色桶体')):
        with group('教学楼前 · 收集桶'+str(i),PATH,asset=True,detail='fitting'):
            def ring_points(h,w,d):
                return [(s*w*.5,t*d*.5,h) for s,t in [(-1,-1),(-1,1),(1,1),(1,-1)]]
            bot=ring_points(.082,.443,.409);top=ring_points(.883,.567,.569)
            for j in range(4):
                q=(j+1)%4
                face(k,[bot[j],bot[q],top[q],top[j]],cols=[.575,.575,.919,.919])
            box(k,0,0,.871,.597,.606,.047,base=True)
            box(k,0,0,.915,.552,.529,.025)
            box('暗框',0,.001,.076,.426,.383,.032)
            for x in (-.225,.225):
                tube('入口地排',(x-.04,.163,.097),(x+.04,.163,.097),.082,N=11,caps=True)
                col(k,x,-.24,.846,.036,.134,9)
            tube(k,(-.258,-.241,.961),(.258,-.241,.961),.027,N=7)
            box('门厅铝',0,.262,.598,.212,.011,.133,.924)
            for j in range(4):box('栏杆',0,.269,.622+.024*j,.142,.002,.009)
    with assembly('01'):
        for s,u,angle in [(1,805.69,-pi/2),(-1,827.32,pi/2)]:
            for j,v in enumerate([505.79,519.,532.21]):
                place('校内展板 · '+str((j+(1 if s==1 else 2))%4),*P(u,v,.031),angle)
                with at(*P(u,v),angle):solid(0,0,4.045,.248,'post')
        for u,v,a in [(807.88,549.6,-pi/2),(825.14,549.38,pi/2)]:
            for j in range(2):
                with at(*P(u,v),a):
                    place('教学楼前 · 收集桶'+str(j),j*.68-.271,0,.112,(-.05 if j==0 else .031))
                    solid(j*.68-.271,0,.583,.587,'post')
