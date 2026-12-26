"""西北生活区。窗、门厅与低檐参考操场北望照片、学生影像和航拍。
宿舍编号沿用校图，开间和雨篷样式据相邻宿舍类推。
"""
from finishes import *
from porches import glazed_entry,stoop
from grandstand import storage_door
import random

# Dimensions are in the same plan units as the anchors in finishes.py.
# The last value counts bays. The short and long blocks use the same pitch.
WINGS={11:(76.2,28.5,10),12:(99.4,28.6,13),13:(99.5,28.5,13),14:(76.5,28.3,10),15:(91.74,28.78,12)}
BAY=3.60
ENTRY={11:5,12:8,13:7,14:5,15:5}
def entry_offset(num):
    return (ENTRY[num]-(WINGS[num][2]-1)*.5)*BAY
def entry_uv(num):
    u,v=centers[num-1]
    x=entry_offset(num)/S
    return (u,v-x) if num==15 else (u+x,v)
PLINTH=mat('宿舍 · 青灰勒脚','69645c','grey_plaster.jpg',1.484,.78,norm=.333)
PALE_ROOF=mat('宿舍 · 浅灰卷材','918b80','bitumen.jpg',13.248,.772,norm=.311)
ROOF=mat('宿舍 · 沥青面','494b44','bitumen.jpg',13.332,.836,norm=.371)
PALE=mat('宿舍 · 浅色面砖','f7f4ec','wall.jpg',3.21,.689,norm=.196)
PEACH=mat('宿舍 · 门头','dab7a0','wall.jpg',3.24,.617,norm=.146)
TRIM=mat('宿舍 · 米色铝框','dadbd4','chalk.jpg',1.34,.446,.286)
STONE=mat('宿舍 · 水磨石','bcb8ac','granite.jpg',1.557,.624,.048,norm=.235)
INSET=mat('宿舍 · 窗内沿','393f3c',rough=.741)
STEEL=mat('宿舍 · 杆件','8f9090','chalk.jpg',.943,.491,.416)
BLUE=mat('宿舍 · 蓝色搪瓷','2b5770',rough=.468,metal=.219)
FH=3.316
TOP=FH*4+.375

def window(x,y,z,w,h,seed,opening=False,aux=False):
    # Square lights, high transoms, two fixed side panes. Tiny variations
    # in the curtains and vents keep adjacent rooms from being identical.
    with at(x,y,z):
        wide=w*.5
        sep=h*.773
        a=seed.randrange(4)*.25+.004
        b=seed.randrange(4)*.25+.004
        tone=seed.uniform(.794,1.017)
        box('阴缝',0,.012,-.064,w+.183,.054,h+.148,.684)
        wall('窗',-wide,.05,wide,.05,0,h,tone,uvrect(.242,.242,a,b))
        for s in (-1,1):
            box(PALE,s*(wide+.121),.069,-.118,.082,.16,h+.223,.958,True)
            box(TRIM,s*(wide+.021),.087,-.029,.061,.071,h+.064,.934)
            box(INSET,s*(wide-.024),.069,-.012,.016,.039,h+.027)
        box(PALE,0,.075,h+.061,w+.307,.179,.084,.972,True)
        box(STONE,0,.136,-.134,w+.328,.295,.097,.981,True)
        box('阴缝',0,.236,-.137,w+.249,.037,.03,.884)
        for v in (0,sep,h):
            box(TRIM,0,.093,v-.027,w+.138,.087,.062,.911 if v==sep else 1.,True)
        spacers=[-.231*w,.231*w] if not aux else [0.]
        for u in spacers:
            box(TRIM,u,.088,0,.048,.061,h,.922)
            if not aux:box(TRIM,u,.127,sep*.445,.073,.032,.138,.868,True)
        box(INSET,0,.074,sep-.069,w,.032,.016,.791)
        if opening:
            # One top-hung vent. The hinge remains on its upper edge.
            left,right=(-.231*w,.231*w) if not aux else (0.,wide)
            p,q=(left,.313,sep+.072),(right,.313,sep+.072)
            e,f=(right,.111,h-.023),(left,.111,h-.023)
            wall(INSET,left,.067,right,.067,sep+.017,h-sep-.034,.762)
            face('深窗',[p,q,e,f],t=.811)
            for u,v in zip([p,q,e,f],[q,e,f,p]):
                tube(TRIM,u,v,.021,N=5)

def downpipe(x,y,height):
    with at(x,y,0):
        col('窗框',0,.106,.306,.056,height-.364,9,.943)
        for k in range(4):
            for j in (1.04,2.796):
                z=k*FH+j
                if z>height-.055:continue
                box('支架',0,.087,z,.154,.144,.024,.856)
                col(TRIM,0,.106,z-.053,.064,.066,9,.92)
        tube(TRIM,(0,.106,.342),(0,.269,.163),.061,N=8)
        tube(INSET,(0,.266,.167),(0,.272,.159),.047,N=8,caps=True)
        rect('路边',0,.402,.334,.661,.041,.819)

def porch(num,y,width,seed):
    # Central glazed entry, projecting cream balcony above it, and pale
    # tiled piers at the doors. The longer wings have a shallow canopy.
    with at(0,y,0):
        deep=1.525 if num in (11,14,15) else 1.012
        half=min(2.042,width*.5-.193)
        higher=num in (11,14,15)
        if not higher:half=1.888
        glazed_entry(-.16,.455,.217,2.296,2.664,4,False,'窗框')
        stoop(0,.031,2*half+.479,1,deep+.637,.268,.189,STONE)
        for side in (-1,1):
            x=(half-.136)*side
            box(PALE,x,deep*.396,0,.299,deep*.831,3.206,.959)
            box(PLINTH,x,deep*.396,0,.325,deep*.849,.266)
            box(TRIM,x,deep*.416,2.936,.341,deep*.858,.085,.946,True)
            solid(x,deep*.396,.299,deep*.831)
        box(PALE,0,.224,.207,2*half-.21,.463,2.803,.928)
        solid(0,.208,2*half-.217,.467)
        # Recessed vestibule light and a blue plate to the right of the door.
        box('灰泥',0,.298,2.944,2*half-.127,.615,.174,.944,True)
        box('暗框',1.339,.489,.92,.512,.067,1.587,.796)
        box('灰泥',1.339,.536,1.066,.414,.03,1.214,.911)
        for j in range(2):
            for k in range(3):
                xx=1.231+.212*j
                box('窗框',xx,.566,1.163+.353*k,.176,.009,.258,.998)
                box(BLUE,xx,.573,1.377+.353*k,.158,.01,.028,.824)
        box(PALE,0,deep*.52,3.003,half*2+.552,deep+.328,.172,.95,True)
        box(PEACH,0,deep*.52,3.17,half*2+.581,deep+.35,.329,.985,True)
        box(TRIM,0,deep*.52,3.495,half*2+.649,deep+.468,.054,.998,True)
        box('窗框',0,deep*.52,2.987,.873,.226,.038,.903,True)
        name='一二三四五'[num-11]+'号宿舍'
        sign(name,1.34,.259,0,deep*1.02+.176,3.201,'dark','hei')
        for k in range(1,4):
            z=FH*k
            if higher:
                projection=deep-.078
                if k>1:box(STONE,0,projection/2,z+.132,2*half+.126,projection+.125,.171,.964,True)
                box(PALE,0,projection,z+.271,2*half+.106,.142,1.024,.954,True)
                box(STONE,0,projection,z+1.288,2*half+.181,.192,.084,1.,True)
                for s in (-1,1):
                    x=s*(half-.034)
                    box(PALE,x,projection/2,z+.273,.177,projection,1.052,.906)
                    box(STONE,x,projection/2,z+1.293,.24,projection,.081,.966,True)
                box('阴缝',0,.041,z+.286,2.94,.123,2.437,.648)
                wall('门厅玻璃',-1.413,.127,1.413,.127,z+.284,2.376,.911)
                for u in [-1.4,-.484,.483,1.4]:
                    box('窗框',u,.174,z+.29,.073,.064,2.401,.963)
                for v in [.35,2.23,2.685]:
                    box('窗框',0,.172,z+v,2.914,.088,.066,.962)
            else:
                window(0,.0,z+.987,1.862,1.748,seed)
        if higher:
            box(PALE,0,.728,TOP-.451,2*half+.447,1.807,.23,.958,True)
            box(TRIM,0,.737,TOP-.229,2*half+.483,1.86,.057,1.,True)



def dorm_shell(w,d,num):
    # The white parapet on the aerial view rounds off each outside corner.
    # Both ends retreat slightly behind the principal plane of the elevation.
    from grounds import polygon,rounded
    ends=3.571
    inset=.379
    radius=.951
    hh=d/2-inset
    head=w/2-ends
    edge=rounded(0,0,w,d-2*inset,radius,7)
    roof=PALE_ROOF if num in (11,12) else ROOF
    polygon(edge,roof,TOP+.068,.973)
    rect(roof,0,0,head*2,d,TOP+.077,.974)
    solid(0,0,head*2,d)
    for side in (-1,1):
        # Two short strips approximate the corner without a square collision.
        solid(side*(head+(ends-radius)/2),0,ends-radius+.006,hh*2)
        solid(side*(w/2-radius/2),0,radius+.015,hh*2-radius*.46)
    outline=[]
    for a,b in zip(edge,edge[1:]+edge[:1]):
        outline.append(a)
        if abs(a[0]-b[0])>w*.6:
            side=1 if a[1]>0 else -1
            outline.extend([(side*head,side*hh),(side*head,side*d*.5),
                            (-side*head,side*d*.5),(-side*head,side*hh)])
    for p,q in zip(outline,outline[1:]+outline[:1]):
        a,b=q,p
        length=dist(a,b)
        wall(PALE,*a,*b,.02,TOP+.26,cols=[.818,.818,1.,1.])
        with at((a[0]+b[0])*.5,(a[1]+b[1])*.5,0,atan2(b[1]-a[1],b[0]-a[0])):
            box(PLINTH,0,.007,.016,length+.016,.048,.434,.912)
            box(STONE,0,.015,.442,length+.017,.066,.039,.917)
            box(PALE,0,-.091,TOP-.13,length+.051,.189,.444,.956)
            box(ROOF,0,-.191,TOP+.045,length+.041,.025,.261,.874)
            box(TRIM,0,-.07,TOP+.298,length+.082,.294,.089,.93,True)
            for z in (FH+.113,2*FH+.113,3*FH+.113,TOP-.53):
                box('阴缝',0,.014,z,length+.014,.04,.025,.954)
                box(PALE,0,.023,z-.064,length+.029,.057,.062,.989,True)
            if length>2.91:
                box('阴缝',0,.013,TOP-.232,length+.047,.068,.056,.956)
                box(PALE,0,.014,TOP-.173,length+.087,.114,.104,base=True)
    # Keep the field of the roof flat. The far ends are separated by
    # a membrane joint on the two light-coloured roofs.
    for side in (-1,1):
        x=side*(head-.129)
        if num in (11,12):
            rect(ROOF,x,0,.117,d-.422,TOP+.095,.817)
            rect(TRIM,x+.139,0,.081,d-.411,TOP+.089,.761)
        for v in (-1,1):
            xi=x-side*.34
            col('机座',xi,v*(hh-.442),TOP+.074,.157,.231,9)
            col('铝',xi,v*(hh-.442),TOP+.302,.089,.386,10)
            col(TRIM,xi,v*(hh-.442),TOP+.684,.152,.059,10)
    for i,x in enumerate(seql(-head+.388,head-.388,round(w/1.489))):
        rect(ROOF,x,0,.024,d-.435,TOP+.084,.832 if num in (11,12) else .925)
    # A narrow line of equipment appears at the southern edge of the two
    # longer buildings in the field footage. Its exact use is unresolved.
    if num in (12,13):
        for j in range(22):
            x=(j-10.5)*1.719;y=hh-.48
            box('机座',x,y,TOP+.092,1.592,.421,.097)
            box(ROOF,x,y,TOP+.19,1.62,.45,.253,.716 if j%3==0 else .813)
            box('屋面风管',x,y,TOP+.448,1.632,.462,.026,.853)
        for s in (-1,1):
            tube(STEEL,(-18.914,y+s*.187,TOP+.491),(18.914,y+s*.187,TOP+.491),.039,N=7)

def end_bays(num,w,side,seed):
    # Five narrower openings are visible on the south end of building 15.
    # The other blocks have small projecting landings on the west elevations.
    with at(a=side*pi/2):
        y=w/2
        balcony=side==1 and num!=15
        for k in range(4):
            for j in (-2,-1,0,1,2):
                if not j and balcony:continue
                x=2.308*j
                window(x,y,FH*k+1.091,1.224 if j else 1.556,1.703,seed,k>0 and seed.random()<.109,True)
            if not balcony:continue
            z=k*FH+.237
            if k==0:
                glazed_entry(0,y+.031,.206,2.164,2.568,3,False,'窗框')
                box(STONE,0,y+.475,.018,2.731,.959,.185)
                step(0,y+.475,2.74,.96,.206)
                box(PEACH,0,y+.55,3.037,2.838,1.206,.311,base=True)
                continue
            box('窗框',0,y+.031,z,1.981,.082,2.43,.945)
            wall('门厅玻璃',-.872,y+.098,.872,y+.098,z+.096,2.222,.796)
            for mx in (-.426,.426):
                box(TRIM,mx,y+.136,z+.094,.056,.073,2.215)
            for v in (.755,1.731):
                box(TRIM,0,y+.146,z+v,1.786,.063,.066)
            box(STONE,0,y+.553,z-.27,2.731,1.202,.212,.851,True)
            box(PALE,0,y+1.042,z-.07,2.711,.138,1.101,.963)
            box(TRIM,0,y+1.042,z+1.027,2.788,.24,.076,.943,True)
            for j in (-1,1):
                box(PALE,1.268*j,y+.51,z-.074,.164,1.091,1.108,.961)
                box(TRIM,1.268*j,y+.51,z+1.026,.231,1.072,.079,.937,True)
        if balcony:
            box(PALE,0,y+.597,TOP-.529,2.893,1.34,.202,.934,True)
        for a in (-1,1):downpipe(3.414*a,y,TOP+.074)

def dorm(num):
    length,depth,n=WINGS[num]
    w=length*S;d=depth*S
    seed=random.Random(56100+num)
    with group(label(num),RES,*P(*centers[num-1]),-pi/2 if num==15 else 0):
        dorm_shell(w,d,num)
        for side in (1,-1):
            with at(a=0 if side==1 else pi):
                front=side==1
                y=d*.5
                for i in range(n):
                    if front and i==ENTRY[num]:continue
                    x=(i-.5*(n-1))*BAY
                    inset=.379 if i in (0,n-1) else 0.
                    for k in range(4):
                        window(x,y-inset,k*FH+.957,1.742 if inset else 1.821,1.851,seed,k>0 and seed.random()<.118)
                for sign0 in (-1,1):
                    downpipe(sign0*(w/2-3.708),y,TOP+.074)
                    x=sign0*(n*.5-2.0)*BAY
                    if abs(x-entry_offset(num))>2.953 or not front:
                        downpipe(x-.072,y,TOP+.052)
                    if (sign0+num)%3!=0:
                        u=sign0*(n*.5-3)*BAY
                        if not front or abs(u-entry_offset(num))>2.94:
                            place('外墙 · 空调室外机',u,y+.032,1.277 if front else 4.97,scale=.942)
                if front:
                    with at(entry_offset(num)):
                        porch(num,y,BAY+1.181,seed)
            end_bays(num,w,side,seed)

def service_yard(facade,glazing):
    # Heights and openings on the service row remain approximate. Main
    # dimensions follow the north court and the brighter parapet on 18.
    with group(label(18),RES,*P(*centers[17])):
        w,d=39.9*S,33.2*S
        foundation(0,0,w,d,11.06,foot=PLINTH)
        facade(w,d,3,'plain',span=3.59,fh=3.53)
        rect(ROOF,0,0,w-.32,d-.32,11.301,.873)
        foundation(7.532,8.58,4.636,1.412,10.94,foot=PLINTH)
        for k in range(3):
            glazing(7.52,9.297,.762+3.53*k,2.016,2.089,'stair')
        for x,y in ((1.698,-1.645),(1.71,.637),(-5.73,.491),(-5.694,-2.035)):
            r=.739 if x>0 else .375
            col('机座',x,y,11.299,r*1.12,.33,14)
            col('屋面风管',x,y,11.62,r*.82,.819,12)
            col('窗框',x,y,12.34,r,.107,18,r2=r*.92)
        for s in (-1,1):downpipe((w/2-.653)*s,-d/2,11.346)
    with group(label(19),RES,*P(*centers[18])):
        w,d=32.82*S,56.22*S
        arm=20.91*S
        neck=14.77*S
        cy=-d/2+neck
        span=d-neck
        # The exposed wing turns south at the west end.
        for x,y,dx,dy in ((0,-span/2,w,neck),((arm-w)/2,neck/2,arm,span)):
            foundation(x,y,dx,dy,7.028,foot='褐砖')
            rect(ROOF,x,y,dx-.406,dy-.419,7.267,.923)
        for k in range(2):
            z=3.33*k+1.046
            for side in (-1,1):
                with at((arm-w)/2,neck/2,0,side*pi/2):
                    for i,u in enumerate(seql(-8.113,8.113,5)):
                        glazing(u,arm/2+.027,z,1.977,1.811)
                        if k==0 and side==-1 and i in (1,3):
                            place('外墙 · 空调室外机',u+.345,arm/2+.027,2.925,scale=.849)
            for u in seql(1.616-w/2,arm-w/2-1.616,3):glazing(u,d/2+.023,z,1.691,1.814)
            with at(0,-d/2,0,pi):
                for x in seql(-6.46,6.46,5):glazing(x,.013,z,1.87,1.731)
            if k:glazing(arm/2,cy+.026,z,2.061,1.778)
        glazed_entry(arm/2,cy+.026,.227,2.211,2.651,2,False)
        stoop(arm/2,cy+.024,3.051,1,1.083,rise=.192,k=STONE)
        box(STONE,arm/2,cy+.774,3.033,3.85,1.63,.188,base=True)
    with group(label(17),RES,*P(*centers[16])):
        w=56.08*S;d=28.714*S
        foundation(0,0,w,d,4.236,foot=PLINTH)
        for s in [-1,1]:
            with at(a=0 if s==1 else pi):
                for x in seql(-11.671,11.671,9):
                    if s==1 and abs(x)<1:continue
                    glazing(x,d*.5,2.394,1.946,.939,'stair')
                for x in [-12.791,12.791]:downpipe(x,d*.5,4.37)
            with at(a=s*pi/2):
                for x in seql(-5.2,5.2,4):
                    glazing(x,w*.5,2.453,1.815,.899,'plain')
        glazed_entry(0,d*.5,.228,2.332,2.867,2,False)
        stoop(0,d*.5,3.32,1,1.467,rise=.192,k=STONE)
        box(PEACH,0,d*.5+.728,3.33,4.383,1.897,.257,base=True)
        for x in [-8.064,-3.171,3.171,8.064]:
            box('机座',x,-2.352,4.466,1.498,1.292,.287)
            box('保温层',x,-2.41,4.751,.904,.862,.609)
            for z in [5.087,5.172,5.273]:box('铝',x,-2.411,z,.988,.959,.057)
        rect(PALE_ROOF,0,0,w-.449,d-.47,4.472,.913)
        for x in (-10.901,-5.614,5.613,10.903):
            box(ROOF,x,0,4.465,.109,d-.538,.072)
        # Low, lighter extension attached to the west gable on later aerials.
        extra=35.37*S
        with at(-(w+extra)*.5,0):
            foundation(0,0,extra,d,3.047,foot=PLINTH,cap=False)
            for j in range(9):
                y=(j-4)*d/9
                box('弧顶白板',0,y,3.037,extra+.102,d/9+.008,.149,.928 if j<4 else 1.,base=True)
                box('铝',0,y+d/18,3.131,extra+.111,.044,.083,.81)
            box('檐口',0,d*.5,2.978,extra+.133,.173,.222,base=True)
            for x in (-6.478,-3.833,3.833,6.478):
                glazing(x,d*.5+.021,1.247,1.758,1.224,'plain')
            storage_door(0,d*.5+.012,3.127,2.536)
        with at(0,d*.5):
            for x in seql(-w*.5+.532,w*.5-.532,8):
                box('支架',x,3.39,.022,.115,.119,3.118)
                box(STONE,x,3.39,.01,.294,.304,.245)
                solid(x,3.39,.268,.282,'post')
                beam('支架',(x,.08),(x,3.463),.104,3.004,.171,base=True)
            box('屋面风管',0,3.429,3.031,w,.135,.168,base=True)
            box('弧顶白板',0,1.817,3.171,w,3.636,.092,.872,base=True)
    with group(label(20),RES,*P(*centers[19])):
        w=56.91*S;d=23.18*S
        foundation(0,0,w,d,3.694,foot=PLINTH,cap=False)
        for x in seql(-11.97,11.97,5):
            storage_door(x,d*.5,3.008,2.705)
            for z in (3.054,3.146,3.242):box('铝',x,d*.5+.092,z,2.997,.131,.059,.866)
        for s in (1,-1):
            edge=(d*.5+.321)*s
            pts=[(-w*.5-.28,0,4.809),(w*.5+.28,0,4.809),
                 (w*.5+.28,edge,3.758),(-w*.5-.28,edge,3.758)]
            face('板岩',pts if s<0 else pts[::-1])
            box('窗框',0,edge,3.632,w+.628,.09,.16,base=True)
            face(PALE,[(w*.5*s,-d*.5,3.638),(w*.5*s,0,4.797),(w*.5*s,d*.5,3.638)])
            for x in seql(-w*.5,w*.5,34):
                tube('支架',(x,0,4.823),(x,edge,3.775),.031,N=5)
        tube('铝',(-w*.5-.317,0,4.805),(w*.5+.317,0,4.805),.088,N=8,caps=True)



BRICK=mat('生活区 · 拼花小砖','ffffff','dormwalk.jpg',4.809,.857,norm=.435)
def material():
    # Three small bricks in a basket weave, with red and pale strips.
    from surfaces import grid,mortar,normal,store,np,float32,TEX
    g=np.random.default_rng(1221949)
    n=1536
    u,v=grid(n)
    x,y=np.minimum(15.999,16*u),np.minimum(15.999,16*v)
    a=x.astype(np.int32);b=y.astype(np.int32)
    alt=(a+b)%2==1
    xe=np.where(alt,x,y)
    ye=np.where(alt,y,x)
    cell=(ye*3).astype(np.int32)
    seed=g.normal(0,1,(48,16))
    tint=seed[cell,xe.astype(np.int32)]
    mask=(a//3+b//3)%2
    # Wrap the outer stripe exactly at the UV seam.
    mask=np.logical_or(np.logical_or((a==7)|(a==8),(b==7)|(b==8)),(a==0)|(b==0))*.471+mask*.124
    joint=np.minimum(mortar(xe),mortar(ye*3)/3)
    grain=g.standard_normal((n,n)).astype(np.float32)
    edge=np.clip(1.-(joint+.00177*grain)*91.,0.,1.)
    edge2=np.clip(1.-(joint+.00286*grain)*27.7,0.,1.)
    cloud=np.sin(pi*2*(u+v)*2.0)+np.cos(2*3.14*5*u)+np.cos(2*3.14*(3*u-5*v))
    p=tint*8.32+6.96*grain+4.17*cloud-58*edge-13.42*edge2
    col=float32([186,165,146])-mask[:,:,None]*float32([8,46,47])+p[:,:,None]
    store('dormwalk.jpg',col,90)
    normal('dormwalk',-edge*.57-edge2*.687+tint*.015+grain*.054,.902)

def north_fence():
    # Green vertical rails beside the dorm path turn south at the
    # intersection with the court fence. Preserve pedestrian exits.
    with group('23  北弯道 · 宿舍外栏杆',SPORT):
        for x1,y1,x2,y2 in [(312.67,345.32,367.,345.32),(375.77,345.32,429.3,345.32),
                             (442.5,345.32,519.68,345.32),(519.68,345.32,519.68,355.)]:
            d=hypot(x2-x1,y2-y1)*S;n=round(d/2.563)
            with at(*P(x1,y1),atan2(y2-y1,x2-x1)):
                hitline((0,0),(d,0),.119,'fence')
                box(PLINTH,d*.5,0,.016,d,.214,.137,.927)
                for z in (.203,1.774,2.007):
                    box('栏杆',d*.5,0,z,d,.052,.051,base=True)
                for i in range(n+1):
                    xp=i*d/n
                    box('栏杆',xp,0,.035,.111,.126,2.129)
                    box('栏杆',xp,0,2.153,.143,.145,.046)
                    box('支架',xp,0,.046,.213,.226,.256,.809)
                    if i==n:continue
                    for j in range(1,18):
                        u=xp+d*j/(18*n)
                        box('栏杆',u,0,.197,.022,.023,1.969,.795)
                        if j%2:
                            col('栏杆',u,0,2.152,.036,.073,4,r2=.006)
        for x1,x2 in [(313,365.22),(376.33,428.89),(442.88,519.4)]:
            flat('土',x1,344.372,x2,346.088,.061,.821)
            line('路边',P(x1,344.356),P(x2,344.356),.081,.069,.848)

def courtyard():
    with group('生活区 · 宿舍前砖地',PATH):
        for i,(x1,y1,x2,y2) in enumerate([
            (237.9,222,534.61,345.147),(237.9,161,534.61,222.011),
            (535.801,267,619,298.98),(519.86,298.74,535.91,383.668),
            (206,333.51,237.921,350.11),(237.9,345.05,311.874,349.121),
            (510.1,285,538.31,298.28),(520.21,383.598,534.1,456.704)
        ]):
            flat(BRICK,x1,y1,x2,y2,.028+.00111*i,.961 if i%3 else .928)
        for x1,x2,y in [(242,528,282.41),(242,531,289.08),(312,512,343.913),(250,430,225.17),
                         (454,529,257.27),(454,529,243.27),(451,530,230.24)]:
            line(STONE,P(x1,y),P(x2,y),.132,.039,.933)
        for x,y1,y2 in [(240.04,231.,335.),(260.78,232.41,267.05),(347.871,232.,300.),
                         (437.664,272.,343.8),(529.106,249.1,345.52),(474.1,224.,275.47),
                         (497.2,224.,275.88),(410.21,266.93,295.75),(387.941,329.15,345.05)]:
            line(STONE,P(x,y1),P(x,y2),.121,.038,.916)
        for x,y in [(283.28,283.6),(343,283.59),(372.48,283.58),(406.39,283.61),
                    (435.17,283.61),(492.2,287.6),(527.11,286.77),(441.11,314.3),
                    (528.11,334.3),(369.06,342.84),(448.57,342.84),(487.66,342.84),
                    (241.8,253.34),(243.9,311.),(274.16,226.71),(351.6,219.005),(419,210.091),
                    (511.2,233.57),(511.2,257.962),(474.1,259.78)]:
            place('沿道 · 雨水箅子',*P(x,y,.009),pi/2)
        for x,y in [(433.83,284.55),(318.82,284.64),(488.604,341.41),(350.79,224.213),
                    (445.77,247.11),(525.61,309.52),(526.51,373.14),(250.21,279.94)]:
            place('沿道 · 井盖',*P(x,y,.012))
        # Aprons in front of the dormitories. Pale margins run around
        # the pink and buff paving, beside the hedge.
        for num in WINGS:
            u,v=entry_uv(num)
            w,d,_=WINGS[num]
            with assembly(str(num)),group(f'{num}  门前铺地',PATH,*P(u,v),-pi/2 if num==15 else 0):
                y=d*S/2
                box(BRICK,0,y+3.081,.031,5.568,6.17,.134,.944)
                step(0,y+3.081,5.568,6.17,.164)
                for side in [-1,1]:
                    box(STONE,side*2.767,y+3.075,.024,.112,6.188,.15,.961)
        # The canteen's western side and the side of the art hall.
        for x in [520.95,529.73,533.1]:
            line('路边',P(x,352),P(x,455),.091,.044,.954)
        for y in seql(354,445,9):place('沿道 · 雨水箅子',*P(521.78,y,.012))
    north_fence()
