from mesh import *

ACA='01 教学区 · 白楼与拱门'
RES='02 生活区 · 宿舍食堂'
SPORT='03 文体区 · 看台球场'
GATE='04 东门 · 校名石与广场'
GREEN='05 花园 · 曲桥长廊'
PATH='06 校道 · 铺装与设施'
TREE='07 春日 · 乔木与海棠'
BUSH='08 春日 · 绿篱与草花'
WORLD='09 校外 · 月牙河与街区'
CAM='10 光照与镜头'

names=['教学楼 A 区','教学楼 B 区','教学楼 C 区','图书馆','实验楼','阶梯教室','行政楼','北侧办公楼','南侧办公楼','信息中心','一号宿舍','二号宿舍','三号宿舍','四号宿舍','五号宿舍','食堂','学生洗浴中心','教师公寓','食堂和物业宿舍','仓库','艺术厅','体育馆','田径场','看台','篮球场','网球场（推测）','体育办公楼','泵房','变电设施（暂定）','传达室','校门','南侧用房（待确认）','篮球场边小路']
centers=[(816.51,581.62),(855.8,762.4),(281.03,733),(726.79,390.42),(858.91,393.13),(689.84,562.1),(906.93,445.91),(906.925,536.8),(897.34,626.285),(897.42,718.02),(488,312.15),(406.5,250.2),(383.45,312.35),(302.05,250.45),(220.08,282.62),(583.81,358.8),(490.57,207.26),(327.85,187.8),(279.83,187.85),(383.81,182.85),(576.1,446.72),(583.91,716.56),(416.1,535),(289.56,534.62),(574.3,571.36),(676.155,733.422),(287.84,362.76),(218.55,375.37),(793.69,347.51),(1013.46,547.223),(1016.93,581.53),(443,757.39),(640,576)]
def smooth_material(k):
    return k.startswith(('海棠 · ','池心石雕')) or k in {'水边铭石','树皮','杨树皮','斑驳浅皮','高枝褐皮','树干 · 石灰水','树梢','锦鲤','嫩叶','老叶','叶背','白蕊','槐瓣','槐苞','槐萼','花瓣内','花瓣外','蓓蕾','嫩萼','槐蕊'}
def label(num):
    return f'{num:02}  {names[num-1]}'
for i,(name,p) in enumerate(zip(names,centers)):mark(i+1,name,*p)
# Architectural finishes
mat('瓷砖','ffffff','wall.jpg',3.6,.65,norm=.15)
mat('灰泥','eeece2','chalk.jpg',3.2,.78,norm=.18)
mat('檐口','dfdbcb',rough=.62)
mat('阴缝','918f86')
mat('勒脚','796c65','chalk.jpg',1.2)
mat('褐砖','904a39','chalk.jpg',2)
mat('风扇外罩','ffffff','condenser.jpg',1.,.596,.151)
mat('塑钢','353d43',rough=.51,metal=.22)
mat('空调机身','dbd9cd',rough=.52,metal=.17)
mat('支架','84847c',rough=.47,metal=.36)
mat('窗框','e2e6df',rough=.42,metal=.17)
mat('暗框','495450',rough=.45,metal=.26)
mat('窗','ffffff','window.jpg',1,.28,.15,kind='glass')
mat('蓝窗','427182',rough=.2,metal=.24,kind='glass')
mat('深窗','213340',rough=.18,metal=.22,kind='glass')
mat('防水层','827f79','bitumen.jpg',14.194,.95,norm=.23)
mat('石灰','e3e1d6','chalk.jpg',1.5)
mat('琉璃瓦','384045','chalk.jpg',1.5,.58)
mat('板岩','69716b','chalk.jpg',1.8)
mat('老金','c79b54',rough=.34,metal=.60)
mat('铜','454541','chalk.jpg',1.5,.52,.33)
mat('宝蓝','234959')
mat('丹漆','9a3729',rough=.53)
mat('红漆','c8361f')
mat('松木','935638','chalk.jpg',1.4)
mat('锈钢','824934',rough=.56,metal=.22)
mat('栏杆','33413d',rough=.46,metal=.39)
mat('铝','bbbfba',rough=.37,metal=.48)
mat('磁白','f0eee5',rough=.48)
mat('黄漆','f3c04e')
mat('黑漆','252c2d')
mat('绿漆','197453')
mat('路灯','faf7e9',rough=.28)
mat('门石','582633','granite.jpg',1.31,.328,.024)
mat('门石座','4a2526','granite.jpg',1.33,.406,.035)
mat('字面 · 旧铜','c59b5c','granite.jpg',1.26,.392,.556)
mat('字面 · 金漆','d49329',rough=.312,metal=.627)
mat('字面 · 赭金','bf711a',rough=.367,metal=.52)
mat('字面 · 石绿','244436',rough=.81)
mat('字面 · 朱砂','952e24',rough=.759)
mat('铜字侧边','6e4225',rough=.41,metal=.45)
mat('铜字旧痕','c29660','granite.jpg',1.48,.45,.248)
mat('铭牌阴影','37372f',rough=.55)
mat('基石','b6aa96','granite.jpg',1.5)
mat('浅赭石','d0b99c','granite.jpg',1.7)
mat('岩石','b6babb','rock_boulder_dry.jpg',3.4,.94,norm=.52)
mat('混凝土','e6e3de','pavement.jpg',7.6,.86,norm=.34)
mat('铺地','e6ded5','pavers.jpg',6,.78,norm=.34)
mat('路边','aca597','granite.jpg',1.1)
mat('透水砖','bb8b72','pavers.jpg',3,.84,norm=.4)
mat('径路','c6bdaa','pavement.jpg',6,.86,norm=.36)
mat('草地','ffffff','lawn.jpg',3.2,.96,norm=.5)
mat('空地','969681','grass_path_2.jpg',5)
mat('马路','ffffff','asphalt_02.jpg',6.5,.92,norm=.36)
mat('公寓','ffffff','tower.jpg',1,.73)
mat('远墙','d5c6ae','chalk.jpg',4)
mat('橡胶','b75954','track.jpg',3.206,.894,norm=.492)
mat('球场','3d6a58','court.jpg',4.913,.865,norm=.41)
mat('界外','815649','court.jpg',4.973,.89,norm=.412)
mat('球场褪漆线','beb397','court.jpg',2.701,.877,norm=.118,kind='paint')
mat('白线','f5f2df','chalk.jpg',3.,kind='paint')
mat('足球草','537445','turf.jpg',3.27,.95,norm=.512)
mat('铁网','ffffff','wire.png',1.35,.73,clip=.32,kind='net')
mat('绳网','ffffff','net.png',1.15,.82,clip=.28,kind='net')
mat('玻板','638486',rough=.22,kind='board')
mat('旗面','e3301c')
mat('旗星','ffdb53')
mat('水','3f6250','ripple.jpg',4.1,.149,.04,.385,kind='water')
mat('南池水','495f39','ripple.jpg',4.16,.147,.04,.379,kind='water')
mat('圆池水','456354','ripple.jpg',4.2,.151,.04,.34,kind='water')
mat('池床','48533c','rock_boulder_dry.jpg',2.37,.974)
mat('锦鲤','ffffff',rough=.43,kind='koi')
mat('倒影','81947b',rough=.46,kind='ripple')
mat('鱼','db7040')
mat('树皮','dacbbd','bark_brown_01.jpg',1.75,.99,norm=.54)
mat('树梢','635343')
mat('土','746956','grass_path_2.jpg',2.9)
mat('落英','fad5d9')
mat('小白花','f9f5df')
for k in ('槐叶','白槐','海棠','海棠浅','乔木','柳梢','黄杨','草丛','柏','疏林','花冠'):
    mat(k,'ffffff',k+'.png',1,.94,clip=.197 if k in ('海棠','海棠浅','白槐','槐叶','乔木') else .33,kind='leaf')
mat('篱','ffffff','hedge.jpg',1.3,.99,norm=.56,kind='bush')
mat('暗沿','302c24','shadow.png',1,1,clip=.001,kind='shade')

# Large lettering is raised, with separate bronze faces and dark returns.
# Smaller wayfinding signs use cutout textures for distance readability.
glyphfile=BUILD/'glyphs.json'
glyphs=json.loads(glyphfile.read_text(encoding='utf8')) if glyphfile.exists() else {}
def raised(text,w,h,x,y,z,style,f,depth,tilt):
    open_face={'gold':'字面 · 金漆','bronze':'字面 · 赭金','green':'字面 · 石绿','redstone':'字面 · 朱砂'}[style]
    step=w/len(text)
    if f=='calli' and style!='redstone':open_face='字面 · 旧铜'
    if style in ['green','redstone']:
        thick=.009
    else:
        thick=min(.147,max(.024,h*(.054 if f=='calli' else .083)))
    if text=='敦品励学':thick=.189
    wall='铜字侧边' if style not in ['green','redstone'] else '铭牌阴影'
    front_offset=depth+thick*.69
    # Letterform local axes are right along the slab, up the incline and
    # out normal to the polished face. The back is embedded in the granite.
    lift=min(h*1.038,step*1.033)
    for i,ch in enumerate(text):
        if ch==' ':continue
        cx=x+(i-(len(text)-1)*.5)*step
        pts,tris,edges=glyphs[f+'-'+ch]
        mid=.287 if f=='calli' else .337
        def point(t,j):
            u,v=pts[j]
            v=h*.504+(v-mid)*lift
            return (cx+(u-.5)*lift,y-v*sin(tilt)+t*cos(tilt),z+v*cos(tilt)+t*sin(tilt))
        front=[point(front_offset,j) for j in range(len(pts))]
        back=[point(-.003 if text!='敦品励学' else front_offset-thick,j) for j in range(len(pts))]
        brightness=(.902,.981,.874,.854,.956,.906,.829,.917,.851,.789)[i%10] if f=='calli' else 1.
        for a,b,c in tris:
            face(open_face,[front[a],front[b],front[c]],[(pts[k][0]*.707,pts[k][1]*.75) for k in (a,b,c)],brightness)
            face(wall,[back[c],back[b],back[a]])
        # Folded metal rim on the large letters. The narrow, warmer return
        # makes the calligraphy read in profile as well as in direct sunlight.
        side=front
        if f=='kai' and text in ('敦品励学','砥砺品德','勤奋学习'):
            margin=.0193 if text=='敦品励学' else .0145
            normals=[[0.,0.] for _ in pts]
            for a,b in edges:
                dx,dy=pts[b][0]-pts[a][0],pts[b][1]-pts[a][1]
                size=max(1.e-8,hypot(dx,dy))
                for j in (a,b):
                    normals[j][0]+=dy/size;normals[j][1]-=dx/size
            def rim(j,d):
                nx,ny=normals[j]
                off=margin/max(hypot(nx,ny),.858)
                return add(point(d,j),(nx*off,0.,ny*off))
            side=[rim(j,front_offset-.48*margin) for j in range(len(pts))]
            # Leave the original outline at the rear, inset slightly.
            for a,b in edges:face(open_face,[front[b],front[a],side[a],side[b]],t=.856)
        for a,b in edges:face(wall,[side[b],side[a],back[a],back[b]])

signs={}
def sign(text,w,h,x,y,z,style='gold',f='kai',depth=.022,tilt=0):
    if style in ('gold','green','bronze','redstone') and all(c==' ' or f+'-'+c in glyphs for c in text):
        return raised(text,w,h,x,y,z,style,f,depth,tilt)
    tag='字 · '+text+' · '+style
    filename='text'+str(len(signs))+'.png'
    if tag not in mats:
        signs[tag]=[filename,text,style,f,round(w/h,2)]
        mat(tag,'ffffff',filename,1,.50,.15 if style=='gold' else 0.,clip=.34,kind='sign')
    a=h*sin(tilt);b=h*cos(tilt)
    face(tag,[(x-w/2,y+depth,z),(x+w/2,y+depth,z),(x+w/2,y+depth-a,z+b),(x-w/2,y+depth-a,z+b)],uvrect())

def foundation(x,y,w,d,h,base=0,colour='瓷砖',tone=1,foot='勒脚',collide=True,cap=True):
    box(colour,x,y,base,w,d,h,tone,grad=.80*tone)
    if foot:box(foot,x,y,base,w+.055,d+.055,.42,tone)
    if cap:
        box('阴缝',x,y,h+base-.16,w+.14,d+.14,.16)
        box('檐口',x,y,h+base,w+.29,d+.29,.17,base=True)
        box('防水层',x,y,h+base+.17,w-.13,d-.13,.06)
        for side in [-1,1]:
            box('檐口',x+side*(w/2-.02),y,h+base+.15,.18,d,.41)
            box('檐口',x,y+side*(d/2-.02),h+base+.15,w,.18,.41)
    if collide:solid(x,y,w+.05,d+.05)
def door(x,y,w,h=3,z=.18,num=4):
    box('暗框',x,y+.028,z,w+.27,.08,h+.15)
    wall('深窗',x-w/2,y+.08,x+w/2,y+.08,z,h)
    for u in seql(x-w/2,x+w/2,num+1):
        box('铝',u,y+.115,z,.062,.06,h)
    for v in (z,z+h*.76,z+h):
        box('铝',x,y+.114,v,w+.14,.06,.079)
    for side in [-1,1]:box('铝',x+side*.13,y+.165,z+.82,.026,.055,.62)
    box('基石',x,y+.48,0,w+.6,1.1,z)
    if z:step(x,y+.48,w+.6,1.1,z)
