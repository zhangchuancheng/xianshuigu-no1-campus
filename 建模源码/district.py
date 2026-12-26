"""月牙河一侧的街景和校外天际线。用旁观尺度表达街区，不建住户内部。"""
from finishes import *

# Slightly wider reference window than the numbered local plan.
# Each unit on this working grid is approximately 0.765 m.
D=S*1.6
def U(x):return 1.6*x-570
def V(y):return 1.6*y-477.5
def W(x,y,z=0):return (X(U(x)),Y(V(y)),z)
def plate(mat,x,y,w,h,z,t=1):
    rect(mat,*W(x,y)[:2],w*D,h*D,z,t)
def slab(mat,x,y,w,h,z,d,t=1):
    box(mat,*W(x,y,z),w*D,h*D,d,t)
def strip(mat,p,q,w,z,t=1):line(mat,W(*p),W(*q),w*D,z,t)
def offset(a,b):return ((a[0]+b[0])*.5,(a[1]+b[1])*.5)
rnd=random.Random(13729)
R=rnd.uniform
mat('暖灰墙','d6c5a8','grey_plaster.jpg',4.1)
mat('米白墙','eee5d3','chalk.jpg',3.3)
mat('楼道窗','65808b','window.jpg',1,.37,.08,kind='glass')
mat('晾台','697578','tower.jpg',1,.63)
mat('铅灰','666467','grey_plaster.jpg',4.2)
mat('外街','b3ada2','pavement.jpg',7.6)
mat('河面','3d6057','ripple.jpg',9.8,.31,.13,.37,kind='river')
mat('远草','a2ac75','grass_path_2.jpg',9.)
mat('街树','729443','lawn.jpg',3.9)
mat('园区蓝','5b7a84','chalk.jpg',3.)
mat('浅屋顶','c7bfae','grey_plaster.jpg',3.)
mat('赭瓦','8e5e4f','grey_plaster.jpg',2.6)
mat('楼影','67645f','pavement.jpg',4.)

def western(y):return 260-.081*y+max(0.,y-785)*.046
def bank(y):
    if y<837:return 1257-.348*y
    if y<950:return 965.724-.243*(y-837)
    v=max(0.,min(218.,y-950))
    return 938.265-.231*v+.00151*v*v+max(0.,y-1168)*.423
def aerial_tower(key,w,d,floors,kind):
    # The south blocks have pronounced continuous vertical fins. The west blocks
    # are lower and resolve into projecting corner bays and small rooftop cores.
    tall=kind=='south'
    h=floors*2.928
    core='暖灰墙' if tall else '米白墙'
    with group(key,WORLD,asset=True,detail='city'):
        box(core,0,0,0,w,d,h,grad=.70)
        box('铅灰',0,0,h+.01,w+.14,d+.12,.172)
        box('阴缝',0,0,h+.19,w+.71,d+.84,.18)
        box(core,0,0,h+.375,w+.45,d+.42,.84)
        box('防水层',0,0,h+1.22,w-.04,d-.07,.074)
        for i,a in enumerate([0,pi,pi/2,-pi/2]):
            with at(a=a):
                length,depth=(w,d) if i<2 else (d,w)
                y=depth*.5
                bays=max(1,round(length/10))
                fw=length/bays
                wall('公寓',-length*.5+.08,y+.042,length*.5-.08,y+.042,.42,h-.71,
                     .985 if i<2 else .886,uvrect(length/(12.1 if i<2 else 14.2),floors*.25))
                for j in range(1,bays):
                    xp=-length/2+j*fw
                    box(core,xp,y+.146,0,.57,.48,h+1.32,grad=.75)
                for side in [-1,1]:
                    box(core,side*(length*.5-.32),y+.16,0,.64,.55,h+1.53,grad=.72)
                    box('阴缝',side*(length*.5-.86),y+.086,0,.27,.25,h+.11)
                # Recessed stair windows on the long elevations
                if tall:
                    for z in [3.15,7.23,h-4.93]:
                        box(core,0,y+.13,z,length+.19,.57,.311)
                    towers=[(-length*.302,.113),(length*.302,.113),(0,.255)] if i<2 else [(0,.26)]
                    for j,(x,sc) in enumerate(towers):
                        width=length*sc;yy=y+(1.91 if sc>.2 else 1.03);z=h+(3.04 if sc>.2 else 1.92)
                        box(core,x,(yy+y)/2,.01,width,yy-y,z,grad=.68)
                        box('铅灰',x,yy+.041,1.4,width*.716,.11,z-2.41)
                        wall('楼道窗',x-width*.345,yy+.115,x+width*.345,yy+.115,2.1,h-2.65,.968,uvrect(1.,floors/4))
                        for b in [-.375,0,.375]:
                            box(core,x+b*width,yy+.169,0,.45 if b else .18,.394,z+.23)
                        for f in range(1,floors):
                            box('阴缝',x,yy+.146,2.928*f,width*.69,.205,.216)
                        box(core,x,(yy+y)*.5,z,width+.38,yy-y+.51,.42)
                        box('防水层',x,(yy+y)*.5,z+.42,width-.34,yy-y,.16)
                        if i<2:
                            for s in [-1,1]:
                                box('勒脚',x+s*(width*.5-.16),yy+.061,0,.33,.47,z+.14)
                else:
                    for z in [3.18,h-9.21,h-6.15,h-3.01]:
                        box(core,0,y+.247,z,length+.21,.74,.301)
                    for s in [-1,1]:
                        x=s*length*.296;w1=min(length*.289,5.39)
                        offset=.774 if i>1 else 1.502
                        z=h+R(.4,2.04)
                        box(core,x,y+.5*offset,.017,w1,offset,z,grad=.74)
                        wall('公寓',x-w1*.467,y+offset+.02,x+w1*.467,y+offset+.02,1.26,h-1.18,.959,uvrect(.43,floors*.25))
                        for u in [-1,1]:box(core,x+u*w1*.47,y+offset-.21,0,.34,.77,z+.64)
                        for f in range(1,floors):
                            box(core,x,y+offset+.065,f*2.928,w1+.11,.41,.203)
                        box('阴缝',x,y+.5*offset,z,w1+.53,offset+.687,.25)
                        box(core,x,y+.5*offset,z+.25,w1+.37,offset+.38,.35)
                    if i<2:
                        box(core,0,y+.76,0,5.04,1.66,h+2.77)
                        wall('公寓',-1.2,y+1.607,1.21,y+1.607,.5,h-.616,.73,uvrect(.233,floors*.25))
        for j in [-1,1]:
            box(core,j*w*.264,0,h+.89,w*.244,d*.919,2.66)
            box('防水层',j*w*.264,0,h+3.54,w*.255,d*.947,.233)
            box('铅灰',j*w*.31,.1,h+3.77,w*.14,1.953,.495)
            col('铝',j*w*.264,-d*.27,h+3.72,.049,3.74,5)
        box(core,0,0,h+1.28,w*.217,d*.53,4.04)
        box('防水层',0,0,h+5.32,w*.243,d*.55,.216)
        for x in [-1.4,1.4]:box('铅灰',x,0,h+5.527,1.3,2.74,.524)
        # A low commercial base softens the junction with the street.
        box('基石',0,0,-.02,w+1.93,d+2.04,3.001,.82)

def in_site(x,y):
    from grounds import border
    u,v=U(x),V(y)
    inside=False
    for (a,b),(c,d) in zip(border,border[1:]):
        if (b>v)!=(d>v) and u<a+(c-a)*(v-b)/(d-b):inside=not inside
    return inside

def scenery_leaf(x,y,s=1.,z=-.548):
    if in_site(x,y):return
    place('街边树'+str(rnd.randrange(3)),*W(x,y,z),R(0,tau),(s,s,s*R(.84,1.29)),
          rnd.choice([(.84,.92,.84),(1,.95,.77),(.88,.917,.77),(.95,1.,.89)]),WORLD)
def alley(p,q,space=10,scale=.98,scatter=.92,z=-.53):
    count=max(2,round(dist(p,q)/space))
    for t in seql(0,1,count):
        x,y=mixv(p,q,t)
        scenery_leaf(x+R(-scatter,scatter),y+R(-scatter,scatter),scale*R(.72,1.18),z)
def asset_kits():
    for k in range(3):
        with group(f'街边树{k}',WORLD,asset=True,detail='street'):
            col('树梢',0,0,0,.16,3.89,6,r2=.06)
            for i in range(7):
                a=i*2.4;l=R(1.36,2.6)
                dest=(l*cos(a),l*sin(a),R(3.28,6.73))
                tube('树梢',(0,0,2.31),dest,.071,.021,4)
                for j in range(4):
                    u=a+j*1.57+R(-.71,.71);h=R(2.68,4.14);v=(cos(u)*h/2,sin(u)*h/2,R(-.87,.97))
                    dx,dy,dz=v
                    x,y,z=dest
                    pts=[(x-dx,y-dy,z-h/2-dz),(x+dx,y+dy,z-h/2+dz),(x+dx,y+dy,z+h/2+dz),(x-dx,y-dy,z+h/2-dz)]
                    face('疏林',pts,uvrect(),R(.73,1.))
    for k,w,d,n,kind in [('南 · 高层甲',31.72,14.08,30,'south'),('南 · 高层乙',29.06,14.93,28,'south'),
                         ('西 · 高层甲',28.92,15.43,22,'west'),('西 · 高层乙',26.91,15.78,20,'west')]:
        aerial_tower(k,w,d,n,kind)
    for name,f,kind in [('灰顶住宅',6,0),('坡顶住宅',5,1),('旧街屋舍',2,2),('远景楼',9,3),('沿街建筑',3,4),('小高层',16,5)]:
        with group(name,WORLD,asset=True,detail='city'):
            height=f*2.934
            w,d=(48,12) if f<=9 else (27,16)
            box('远墙',0,0,0,w,d,height,grad=.64)
            for j,a in enumerate([0,pi/2,pi,-pi/2]):
                with at(a=a):
                    l,y=(w,d/2) if j%2==0 else (d,w/2)
                    wall('公寓',-l/2+.13,y+.048,l/2-.13,y+.048,.39,height-.59,.931,uvrect(l/13,f*.25))
                    if f>2:
                        for i in seql(-l/2+.4,l/2-.4,round(l/12)+1):
                            box('远墙',i,y+.075,0,.81,.41,height+.31)
                        box('米白墙',0,y+.143,height-.32,l+.5,.68,.39)
                    if j%2==0 and f>=4 and f<8:
                        for u in [-16.,0,16.]:
                            box('远墙',u,y+.42,0,4.,1.001,height+1.55)
                            wall('公寓',u-.81,y+.94,u+.81,y+.94,.57,height-1.09,.871,uvrect(.23,f*.25))
            shade=['浅屋顶','赭瓦','铅灰','灰泥','板岩','阴缝'][kind]
            if kind==1:
                for s in [-1,1]:
                    face(shade,[(-w/2-.5,0,height+2.19),(-w/2-.5,s*(d/2+.52),height),(w/2+.5,s*(d/2+.52),height),(w/2+.5,0,height+2.19)])
            else:box(shade,0,0,height,w+.77,d+.75,.38)
            if f>=3:
                box('阴缝',0,0,height+.38,w-.44,d-.45,.122)
                for j in [-1,1]:
                    box('浅屋顶',w*.27*j,0,height+.48,w*.11,6.22,1.77)
                    box('板岩',w*.27*j,0,height+2.25,w*.122,6.43,.244)
def estate(name,x,y,w,d,angle=0,h=1.,t=1.):
    place(name,*W(x,y,-.53),angle,(w*D/48,d*D/12,h),t,WORLD)
def skyflat(name,x,y,a=0,s=1.):
    place(name,*W(x,y,-.58),a,(1.,1.,s),R(.895,.996),WORLD)
    with at(*W(x,y),a):
        rect('外街',0,0,37.89,26.73,-.346,.87)
        rect('楼影',0,0,34.1,21.26,-.291,.84)

def waterfront():
    # The river is some distance behind the entrance plaza. The banks, cycle path
    # and boulevard share a guide curve so that no trees grow in the water.
    with group('月牙河 · 两岸和沿街道路',WORLD):
        plate('远草',710,589,4500,4500,-.914,.82)
        plate('外街',700,578,1940,1645,-.751,.74)
        ys=[-740,-420,-230,17,196,227,318,429,452,497,568,650,687,715,785,804,837,862,903,945]
        ys+=list(range(965,1166,22))+[1172,1402,1660,2140]
        def ribbon(u,v,k,h,t=1):
            sc=mats[k]['tile']
            for a,b in zip(ys,ys[1:]):
                x,y=bank(a),bank(b)
                face(k,[W(x+u,a,h),W(y+u,b,h),W(y+v,b,h),W(x+v,a,h)],
                     uvrect((b-a)*D/sc,(v-u)*D/sc,a*D/sc,u*D/sc),t)
        for p in [(-17,27,'外街',-.24),(-8.41,8.41,'马路',-.107),(10,21,'草地',-.187,.92),
              (25,109,'河面',-.53),(93.5,119,'外街',-.241),(99,111,'草地',-.153),
              (110,154,'马路',-.131),(128,136,'草地',-.117),(154,161,'外街',-.12),
              (161,171,'草地',-.16),(160,192,'外街',-.269,.85)]:ribbon(*p)
        # Quayside retaining wall with waist-high rail.
        for a,b in zip(ys,ys[1:]):
            x,y=bank(a),bank(b)
            for k in [-.269,.269,131.9]:
                strip('黄漆',(x+k,a),(y+k,b),.113,-.094)
            for k in [-7.76,7.76,111.2,127.4,136.43,152.5]:
                strip('白线',(x+k,a),(y+k,b),.172,-.083)
            for k in [25.7,94.5,9.1,-8.83]:
                beam('基石',W(x+k,a),W(y+k,b),1.01 if k>20 else .42,-.619,.609)
            for u in (26.,94.1):
                tube('栏杆',W(x+u,a,.83),W(y+u,b,.83),.055,N=6)
                tube('铝',W(x+u,a,.47),W(y+u,b,.47),.039,N=5)
                if -60<a<1201:
                    for v in seql(a,b,max(2,round((b-a)/3.87))):
                        col('栏杆',*W(bank(v)+u,v,-.09),.055,.94,6)
            if -360<a<1140:
                for j in range(int((b-a)//12)):
                    v=a+12*j
                    for k in [116.4,122.2,141.8,147.34]:
                        strip('白线',(bank(v)+k,v),(bank(v+6)+k,v+6),.167,-.087)
        for v in range(-215,1293,8):
            if min(abs(v-q) for q in [219,442,829])<23:continue
            x=bank(v)
            for s in [15.6,104.,131.1,165.]:
                if rnd.random()<.11:continue
                if 319<v<810 and s in (15.6,104.):continue
                scenery_leaf(x+s+R(-1.6,1.6),v,R(.66,1.28),-.276)
        for v in [218.,439.]:
            bx=bank(v)
            slab('基石',bx+60,v,82,9,-.67,.97)
            plate('马路',bx+60,v,101,7.65,.32)
            for dy in [-4.6,4.6]:
                beam('米白墙',W(bx+21,v+dy),W(bx+99,v+dy),.39,.26,.76)
        for j in range(13):
            y=674+j*1.085
            strip('白线',(bank(y)-7.45,y),(bank(y)+7.8,y),.458,-.072)
        for y in range(412,820,19):
            if 631<y<670:continue
            place('双臂路灯',*W(bank(y)-10.3,y,-.22),.32,1.19,1.,WORLD)
        # Forecourt, north park and the southern avenue.
        plate('草地',999,465,152,198,-.417,.81)
        strip('草地',(1029,556),(1020,600),41.,-.357,.83)
        strip('外街',(948,770),(989,632),68.,-.361)
        plate('外街',973,583,75,182,-.173)
        plate('外街',988,670,53,62,-.163)
        plate('草地',991,592,7,55,-.13)
        plate('草地',981,737,13,77,-.19)
        flat('铺地',1009,530,1067,633,.011)
        flat('铺地',955,355,1026,534,-.05)
        flat('铺地',943,617,966,780,-.03)
        for j in range(16):
            x=1001.43+.65*j
            strip('白线',(x,636-3.6*j),(x+8.17,637-3.6*j),.146,-.126)
        for m in range(5):
            t=m*tau/5
            strip('铺地',(1029,452),(1029+55*cos(t),452+55*sin(t)),4.,-.321)
        disk('铺地',*W(1029,452)[:2],14.21,-.264)
        disk('草地',*W(1029,452)[:2],8.93,-.241,.81)
        for j in range(28):
            x,y=R(964,1064),R(390,564)
            if x<1005 and y>500 or 1016<U(x)<1072 and 528<V(y)<634:continue
            scenery_leaf(x,y,R(.68,1.21),-.39)
        for v in [660.2,664.1,668.,671.9]:
            strip('白线',(998,v),(1005,v),.115,-.031)
        # Utility roads along the back of the school.
        strip('马路',(483,530),(485,783),11.,-.297,.93)
        strip('铺地',(476,484),(487,786),30.,-.497,.83)
        strip('外街',(215,824),(213,825),21.,-.38)
        for y1,y2 in [(-660,797),(797,1680)]:
            for u,w,z,k in [(-2.,57,-.342,'外街'),(-2.,41,-.269,'马路'),(2.,5,-.241,'草地')]:
                strip(k,(western(y1)+u,y1),(western(y2)+u,y2),w,z)
        plate('草地',594,829,757,52,-.23,.83)
        plate('外街',653,829,2990,54,-.286,.893)
        plate('马路',681,829,2980,32,-.059)
        slab('基石',1025,829,92,33,-.514,.524)
        plate('马路',1025,829,91,30.96,.028)
        for x in [980,1067]:
            for y in [813,845]:
                slab('基石',x,y,1.57,1.57,-.1,1.43)
        for y in [812.81,845.17]:
            slab('基石',1025,y,89,.98,-.22,1.13)
            slab('米白墙',1025,y,89,1.09,.9,.26)
        for y in (828.74,829.26):
            strip('黄漆',(-350,y),(1641,y),.148,.042)
        for y in [814.82,819.27,824.42,833.63,838.62,843.48]:
            for x in range(-342,1616,11):
                strip('白线',(x,y),(x+5.79,y),.163,.041)
        for y in [812.76,845.24]:
            beam('路边',W(207,y),W(947,y),.46,-.29,.348)
            for x in range(268,942,12):
                col('阴缝',*W(x,y),.11,.36,7)
        for x in (616,779,938,1094):
            for u in range(8):strip('白线',(x+u*1.07,815),(x+u*1.07,843),.44,.053)
        for y in range(7,1330,9):
            if abs(y-829)<29:continue
            for u in [-25,2,23]:
                scenery_leaf(western(y)+u,y,R(.71,1.06),-.39)

def close_estates():
    with group('校外 · 南侧街景',WORLD):
        plate('远草',774,1023,318,340,-.593,.91)
        plate('远草',432,971,359,230,-.605,.93)
        for y in [876,917,977,1022]:
            strip('外街',(610,y),(914,y),6.94,-.482)
        strip('马路',(595,849),(634,1104),10.24,-.428)
        strip('外街',(760,844),(761,988),8.64,-.448)
        strip('外街',(608,991),(927,964),10.71,-.417)
        strip('外街',(640,1066),(928,964),12.7,-.469)
        for j,(x,y,a,n) in enumerate([(653,895,-.056,0),(716,894,.016,0),(792,895,.012,1),(855,898,.16,0),
                            (669,968,-.132,1),(751,949,.039,0),(835,985,-.44,1),(779,1016,-.392,1),
                            (727,1041,-.4,1),(664,1054,-.221,1)]):
            skyflat(['南 · 高层甲','南 · 高层乙'][n],x,y,a,.978 if j<4 else R(.7,.96))
            if j<6:alley((x-19,y+19),(x+16,y+19),7.04,.96,1.56)
        for name,x,y,w,d,a,h in [('沿街建筑',424,932,132,24,0,1.27),('沿街建筑',368,904,18,42,0,1.12),
                    ('沿街建筑',476,904,19,42,0,1.14),('沿街建筑',542,916,37,29,0,1.1),
                    ('旧街屋舍',566,938,47,24,0,1.48),('沿街建筑',456,1014,82,23,.079,.96)]:
            estate(name,x,y,w,d,a,h)
        for i in range(3):alley((690,930+69*i),(890-32*i,943+62*i),11.2,1.1,10.2)
        alley((260,855),(930,863),8.73,.92,.79)
        strip('马路',(252,1082),(622,1089),15,-.291)
        for j in range(2):
            for i in range(5):
                x=282+75*i+R(-9,8);y=1051+j*87
                skyflat('西 · 高层乙',x,y,R(-.122,.1),.81)
    with group('校外 · 西侧街景',WORLD):
        strip('远草',(417,225),(375,801),189.,-.609,.846)
        strip('外街',(409,219),(368,728),10.92,-.313)
        plate('远草',378,649,192,292,-.604,.919)
        for i,(x,y,a) in enumerate([(444,253,.066),(426,329,.046),(425,403,-.097),(426,478,-.106),
                (443,556,-.119),(453,625,-.155),(454,704,-.142),(456,777,.044),
                (357,245,.1),(348,315,.099),(349,394,.073),(341,478,.023),
                (330,564,.123),(371,651,-.126),(391,775,-.05)]):
            skyflat('西 · 高层甲' if i%3 else '西 · 高层乙',x,y,a,R(.971,1.044))
            strip('外街',(x-38,y+23),(x+26,y+23),5.,-.39)
            alley((x-24,y-24),(x+20,y-24),6.01,.862,3.41)
        for i in range(3):
            estate('沿街建筑',302-i*5.62,265+i*88,86,29,pi/2+.059,1.59)
        estate('沿街建筑',277,586,112,26,pi/2+.06,1.34)
        for i in range(4):
            t=-1.13+i*.261
            estate('沿街建筑',241+120*cos(t),766+120*sin(t),36,29,t+1.55,1.84)
        alley((468,257),(474,745),9.3,.864,.883)
        for j in range(4):
            y=243+j*142
            alley((308,y),(295,y+120),9.7,.93,1.04)
            strip('外街',(306,y-3),(482,y+13),7.12,-.425)
        plate('远草',110,557,177,459,-.574,.97)
    with group('校外 · 北侧街景',WORLD):
        # North of the teaching court the aerial photograph shows a small estate
        # at an angle to the older, low warehouse strip.
        plate('远草',801,407,338,156,-.599,.932)
        for i,(x,y,w,d,a) in enumerate([(764,323,123,29,.144),(768,378,74,29,.139),(782,437,114,26,.153),
                       (621,365,82,23,.112),(754,403,69,16,.16)]):
            estate('沿街建筑',x,y,w,d,a,1.17 if i%2==0 else .92)
        for j in range(4):
            for i in range(4):
                estate('旧街屋舍',876+i*22.4-j*5.26,326+j*42.8+i*3.6,20,21,.137,1.21,(1.,.898,.764))
        for i in range(3):
            strip('马路',(562,249+i*52),(1116,339+i*52),11.3,-.45)
        strip('马路',(903,148),(841,492),9.51,-.41)
        for x in [610,849,964,1089]:
            alley((x,314+(x-607)*.12),(x-26.,442+(x-591)*.05),6.4,1.,2.83)
        strip('草地',(719,448),(949,483),10.4,-.304,.81)
        alley((723,447),(940,483),5.38,1.11,.78)
        for row in range(8):
            for col0 in range(6):
                x=566+col0*108+(.141*(206-43*row))
                y=-39+row*44+16*col0
                if (row>=7 and col0>0) or (col0==0 and row>=5) or (col0 in (3,4) and row>=6):continue
                a=.172+R(-.11,.09)
                w=R(71,96)
                estate(rnd.choice(['灰顶住宅','灰顶住宅','坡顶住宅']),x,y,w,R(14.1,22.1),a,R(.88,1.21),R(.79,.97))
                strip('外街',(x-57,y+11),(x+57,y+28),7.37,-.475)
                alley((x-48,y-21),(x+43,y-8),11.1,.83,.836)
        for x in (651,768,880,1001,1112):
            strip('马路',(x+21,-61),(x-35,265),8.39,-.433)
        strip('草地',(561,168),(499,377),85.,-.474,.74)
        strip('河面',(552,182),(508,370),67.,-.435,.81)
        strip('外街',(589,175),(546,367),13.21,-.38)
        alley((589,175),(542,367),8.13,.814,1.14)
    with group('校外 · 河东街景',WORLD):
        for j in range(19):
            y=R(838,1101)
            x=bank(y)+R(203,314)
            if (j%2):estate('旧街屋舍',x,y,46,13,.105,R(.85,1.21))
        for a in range(19):
            y=124+a*39
            if abs(y-829)<21:continue
            x=bank(y)+236
            for col0 in range(3):
                w=R(51,103)
                estate(rnd.choice(['旧街屋舍','旧街屋舍','沿街建筑','灰顶住宅']),
                       x+col0*104,y+col0*9,w,R(14.8,23),R(-.026,.15),R(.76,1.36),R(.74,.963))
            strip('外街',(x-58,y+14),(x+290,y+33),8.84,-.282)
            alley((x-51,y-14),(x+32,y-11),11.6,.876,1.07)

def distant_fields():
    # Only the running tracks visible in the middle-distance skyline.
    with group('远景 · 周边体育场',WORLD):
        for x,y,w,l,a in [(364,89,127,214,.06),(120,455,89,167,.055),(71,651,117,204,.078),(279,937,103,165,.04)]:
            r=w*D*.5;v=(l-w)*D*.5
            with at(*W(x,y),a):
                rect('远草',0,0,(w+28)*D,(l+34)*D,-.482)
                for k,c,z in [('橡胶',0,-.391),('足球草',7.2,-.315)]:
                    rect(k,0,0,2*(r-c),2*v,z,.899)
                    for s in [-1,1]:
                        disk(k,0,s*v,r-c,z,.899,26,0 if s>0 else pi,pi if s>0 else tau)
                for d in [1.87,4.36]:
                    for s in [-1,1]:
                        ring('白线',0,s*v,r-d,.16,-.37,0 if s>0 else pi,pi if s>0 else tau,32,.89)
                        rect('白线',s*(r-d),0,.16,2*v,-.37,.89)
                rect('白线',0,0,r*1.43,.176,-.24,.74)
                ring('白线',0,0,r*.229,.18,-.24,t=.71)
            alley((x-w*.55,y-l*.48),(x-w*.65,y+l*.48),9,.83,.98)
    with group('远景 · 街区轮廓',WORLD,shadow=False):
        # A lightweight ring forms a city horizon in free flight.
        for row in range(-10,24):
            y=row*72
            if -92<y<1225:
                strip('外街',(-414,y+32),(153,y+36),9,-.543,.72)
            else:strip('马路',(-743,y+32),(1935,y+36),10,-.54,.81)
            for col0 in range(-7,19):
                x=col0*108
                if (160<x<1300 and -64<y<1215) or (0<=x<280 and 301<y<849):continue
                if (bank(y)-46<x<bank(y)+209) or abs(x-western(y))<48 or (y<938 and y>769):continue
                if (y<839 and x>bank(y)+150 and x<bank(y)+528 and 87<y<871):continue
                if rnd.random()<.136:continue
                u=x+R(-9,7);v=y+R(-7,9)
                if rnd.random()<.242:
                    place('小高层',*W(u,v,-.8),R(-.131,.116),(R(.85,1.29),R(.9,1.6),R(.69,1.43)),R(.73,.88),WORLD)
                else:
                    estate(rnd.choice(['坡顶住宅','灰顶住宅','远景楼']),u,v,R(59,96),R(17,25),R(-.09,.182),R(.75,1.34),R(.78,.971))
                if -40<x<1490 and -190<y<1210:
                    alley((u-42,v-19),(u+31,v-16),13.7,.971,2.27)
        for x in [-519,-302,-75,1451,1654]:
            strip('马路',(x+44,-469),(x-18,1652),17.,-.474,.912)
def build():
    asset_kits()
    waterfront()
    close_estates()
    distant_fields()
