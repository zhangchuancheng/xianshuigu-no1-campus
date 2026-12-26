"""食堂、艺术厅和体育馆。按 2018 年地面相片、2020 年操场上空视角分段建模。"""
from finishes import *

mat('门厅铝','a6a7a0',rough=.326,metal=.595)
mat('门厅玻璃','263b3d',rough=.211,metal=.189,kind='glass')
mat('防撞条','a52623',rough=.653)
mat('屋面风管','888880','chalk.jpg',2.1,.54,.32)
mat('保温层','4c5051','grey_plaster.jpg',1.4,.669,.13)
mat('前厅米黄','d5b577','granite.jpg',1.19,.546,.126)
mat('线脚','a99e8b','chalk.jpg',.92,.632)
mat('台阶红石','773e33','granite.jpg',.92,.574)
mat('弧顶白板','e4e5dd','wall.jpg',6.83,.588)
mat('缝','594a3e',rough=.671)
mat('侧边玻璃','21504a',rough=.203,kind='glass')
mat('机座','67675d','grey_plaster.jpg',1.15,.63)

def glazed_entry(x,y,z,width,height,leaves=6,band=True,k='门厅铝'):
    """The toe, top rail and handles are separate from the projecting landing."""
    with at(x,y,z):
        base=.034
        head=min(2.412,height-.434)
        box('暗框',0,.018,0,width+.209,.142,height+.097,.709,True)
        u=width/leaves
        for j in range(leaves):
            m=-width*.5+(j+.5)*u
            wall('门厅玻璃',m-u*.5,.113,m+u*.5,.113,base,head-base,.839 if j%3 else .78)
            wall('门厅玻璃',m-u*.5,.114,m+u*.5,.114,head,height-head,.927)
            if band:box('防撞条',m,.138,1.112,u-.061,.014,.068)
            for z1,h in ((.002,.174),(head-.131,.141)):
                box(k,m,.143,z1,u-.045,.079,h,.819)
            for s in (-1,1):box(k,m+s*(u/2-.023),.147,.014,.046,.068,head)
            if j%2==0:
                for s in (-1,1):
                    px=m+u*.5+s*.139
                    for z1 in (.67,1.445):tube(k,(px,.147,z1),(px,.266,z1),.0146,N=8)
                    tube(k,(px,.256,.604),(px,.256,1.502),.022,N=9,caps=True)
            if j:box(k,m-u*.5,.141,head,.066,.079,height-head)
        for s in (-1,1):box(k,s*(width*.5+.041),.136,0,.11,.11,height+.046)
        for t in (head,height):box(k,0,.155,t-.037,width+.183,.113,.085,base=True)
        box('阴缝',0,.169,.005,width+.05,.199,.029,base=True)
        # This solid closes the room even where the glazed frame stands proud.
        solid(0,.052,width+.176,.32)

def stoop(x,y,width,steps=2,depth=.946,tread=.327,rise=.152,k='台阶红石'):
    with at(x,y):
        box(k,0,depth/2-.02,.002,width,depth+.04,rise*steps-.002,.887)
        box(k,0,depth/2,.008+rise*steps,width+.036,depth+.019,.023)
        step(0,depth/2,width,depth+.04,rise*steps+.031)
        for j in range(1,steps):
            z=rise*(steps-j)
            q=depth+(j-.5)*tread
            box(k,0,q,0,width+.045,tread+.002,z,.751)
            box(k,0,q,z,width+.091,tread+.041,.031,base=True)
            step(0,q,width+.063,tread+.01,z+.031)
            for dt in (.037,.078):box('线脚',0,q+.5*tread-dt,z+.031,width-.058,.012,.004,.745)
        for i in range(1,round(width/.86)):
            a=width*(i/round(width/.86)-.5)
            box('缝',a,depth/2,rise*steps+.031,.008,depth,.002,.847)

def narrow_light(x,y,z,w,h,bars=2,frame='暗框'):
    # Slender vertical glazing on the curved stair hall and art hall.
    with at(x,y,z):
        wall('阴缝',-w*.5-.046,.03,w*.5+.046,.03,-.063,h+.126,.619)
        wall('门厅玻璃',-w*.5,.061,w*.5,.061,0,h,.941)
        for s in (-1,1):
            box('灰泥',s*(w*.5+.092),.079,-.061,.117,.172,h+.131,.975,base=True)
            box(frame,s*(w*.5-.017),.092,-.029,.044,.068,h+.058)
        for frac in (0,.318,.687,1):
            box(frame,0,.097,h*frac-.024,w+.024,.058,.046)
        for j in range(1,bars):box(frame,w*(j/bars-.5),.117,.0,.052,.055,h)
        box('檐口',0,.119,-.086,w+.129,.243,.067,base=True)

def rooftop_bank():
    # Rectangular bases, centrifugal exhaust covers and the longitudinal duct.
    box('保温层',-10.237,-2.122,10.079,.975,31.204,.658)
    for v in seql(-17.54,13.338,26):box('屋面风管',-10.237,v,10.074,1.019,.062,.712)
    for i,y in enumerate(seql(-15.638,10.832,6)):
        x=-8.626+.064*(i%2)
        box('机座',x,y,9.974,2.38,2.23,.27)
        box('保温层',x,y,10.182,1.974,1.858,.498)
        box('屋面风管',x,y,10.664,2.043,1.96,.13)
        col('暗框',x,y,10.763,.606,.371,18)
        for t in (10.892,11.028,11.154):col('铝',x,y,t,.689,.056,20,r2=.675)
        col('屋面风管',x,y,11.185,.834,.211,23,r2=.5)
        col('窗框',x,y,11.394,.493,.039,23,.782)
        for s in (-1,1):box('支架',x,y+s*.857,9.96,2.17,.087,.369)
    for u in (3.62,7.53):
        box('机座',u,-15.17,9.97,2.673,1.81,.417)
        box('屋面风管',u,-15.17,10.387,2.61,1.793,.656)
        for z in seql(10.439,10.966,6):box('暗框',u,-14.26,z,2.449,.049,.037)

def kitchen_wing(glazing):
    # The west wing runs all the way to the south stair. The return wall
    # is much taller than the dining hall. Two small roofs break the ends.
    with group('16  食堂 · 西侧高翼与端楼',RES,*P(549.87,358.91)):
        w=10.036;d=52.83;y=d*.5
        foundation(0,0,w,d,16.57,foot='褐砖')
        with at(a=pi):
            for x in (-3.41,0,3.41):
                for z in (1.221,5.557,9.991):
                    glazing(x,y,z,2.121,2.072,'plain',x<0 and z>9)
        # Small, flush windows visible on the tall blank face from the field.
        for z in (1.332,6.119,11.019):narrow_light(2.468,y+.018,z,2.246,.823,3)
        for z in (.452,4.726,9.073,15.41):
            box('线脚',0,y+.019,z,w-.114,.036,.021,.913)
        for x in (-4.756,4.794):
            col('窗框',x,y+.127,.239,.071,16.075,10)
            for z in seql(.65,16.03,7):box('支架',x,y+.13,z,.192,.212,.042)
        # Service side overlooks the track. The loading doors have short flat awnings.
        with at(a=pi/2):
            for i,x in enumerate(seql(-24.23,24.23,13)):
                for j in range(3):
                    if not j and i in (2,6,10):continue
                    if not j and i in (0,11):
                        for dz in seql(1.12,2.271,9):box('暗框',x,w*.5+.091,dz,1.671,.176,.07)
                        continue
                    glazing(x,w*.5,1.079+4.393*j,2.046,2.191,'plain',j==1 and i%3==0)
            for x in (-16.154,0,16.154):
                glazed_entry(x,w*.5+.015,.18,3.079,3.07,4)
                stoop(x,w*.5,4.028,1)
                box('檐口',x,w*.5+.755,3.439,4.61,1.663,.244,base=True)
                for off in (-1.521,1.521):
                    tube('支架',(x+off,w*.5+.081,4.23),(x+off,w*.5+1.284,3.664),.025,N=7)
            for x in (-25.844,-10.114,10.114,25.844):
                col('窗框',x,w*.5+.124,.21,.064,16.193,10)
        with at(a=-pi/2):
            for x in seql(-21.61,20.74,11):
                narrow_light(x,w*.5+.016,12.825,1.644,.827,3)
            box('机座',0,w*.5+.045,10.58,d-.213,.124,.094)
        # A small penthouse at the north end and the recessed south parapet.
        with at(.013,-22.918,2.13):
            box('瓷砖',0,0,14.636,9.983,6.971,1.874)
            box('檐口',0,0,16.51,10.192,7.164,.161,base=True)
            box('防水层',0,0,16.669,9.901,6.879,.036)
            for x in (-3.21,1.789):
                box('保温层',x,3.5,15.04,1.4,.136,.779)
                for z in seql(15.112,15.756,7):box('门厅铝',x,3.596,z,1.35,.125,.03)
        for x in (-2.33,1.706):
            box('机座',x,22.636,16.802,1.633,2.46,.331)
            col('屋面风管',x,22.622,17.132,.531,.566,13)
            col('保温层',x,22.622,17.698,.644,.132,15)
        for v in (-19.4,19.34):
            box('檐口',0,v,16.8,w-.098,.164,.49)
        for x in (-4.701,4.701):
            box('机座',x,0,16.8,.298,38.63,.068,.845)
        for v in seql(-18.338,18.333,17):
            box('缝',0,v,16.799,w-.405,.017,.009,.676)
        # The roof lip makes a long, narrow shadow along the upper wall.
        box('檐口',0,y+.035,17.05,w+.203,.244,.084,base=True)

def curved_hall(close_room):
    # The narrow lights continue across the seam and the open steel ring
    # is raised above the coping. All positions use the same 16 controller.
    with group('16  食堂 · 半圆窗与顶环',RES,*P(613.431,392.694)):
        r=7.159;h=9.74
        close_room(r,False)
        n=52
        for i in range(n):
            a=mix(-pi/2,pi/2,i/n);b=mix(-pi/2,pi/2,(i+1)/n)
            f=(a+b)/2
            p=(r*cos(a),r*sin(a));q=(r*cos(b),r*sin(b))
            wall('瓷砖',*q,*p,0,h,cols=(.75,.75,1,1))
            wall('勒脚',*mul((*q,0),1.0024)[:2],*mul((*p,0),1.0024)[:2],0,.385)
            hitline(p,q,.166)
            face('防水层',[(0,0,h+.232),(*q,h+.232),(*p,h+.232)],[(0,0),(q[0]/3,q[1]/3),(p[0]/3,p[1]/3)])
            beam('瓷砖',p,q,.17,h-.234,.758)
            beam('檐口',p,q,.23,h+.521,.068,base=True)
            if 3<i<n-3 and i%3==0:
                with at(r*cos(f),r*sin(f),0,f-pi/2):
                    for z in (1.031,5.527):narrow_light(0,.016,z,.658,2.717,1)
        for s in (-1,1):
            wall('瓷砖',0,0,0,s*r,0,h+.107)
            hitline((0,0),(0,s*r),.141)
        ar=6.719
        for i in range(10):
            a=mix(-1.583,1.583,i/9)
            x=ar*cos(a);y=ar*sin(a)
            col('机座',x,y,h+.193,.177,.217,10)
            col('栏杆',x,y,h+.32,.073,1.642,10)
        for z in (.821,1.166,1.495,1.793):
            chain('门厅铝',arcpoints(0,0,ar,-1.58,1.58,44,h+z),.028,7)
        for k,i,o,z,t in [('栏杆',6.387,6.973,1.819,.109),('板岩',6.245,7.095,1.928,.169),('门厅铝',6.234,7.108,2.089,.044)]:
            a=arcpoints(0,0,i,-1.608,1.608,51,h+z)
            b=arcpoints(0,0,o,-1.608,1.608,51,h+z)
            for j in range(51):
                p,q=a[j],a[j+1];u,v=b[j],b[j+1]
                top=lambda c:(c[0],c[1],c[2]+t)
                face(k,[top(p),top(q),top(v),top(u)])
                face(k,[u,v,q,p],t=.723)
                face(k,[v,u,top(u),top(v)])
                face(k,[p,q,top(q),top(p)])
        col('支架',1.54,1.78,h+.18,.073,3.87,8)
        col('门厅铝',1.54,1.78,h+3.97,.022,.843,7)


def dining_steps():
    # Across the south face, descending east. The second floor is closed,
    # but its exterior door can be reached along two flights and a landing.
    with group('16  食堂 · 南面外梯',RES,*P(597.786,411.765)):
        h=4.49;w=2.572
        height=h/30;run=.351
        glazed_entry(0,-1.985,h,2.567,3.184,2)
        box('瓷砖',0,-.25,h-.314,3.607,3.478,.314,base=True)
        step(0,-.25,3.621,3.478,h)
        for s in (-1,1):
            box('灰泥',s*1.598,-.921,.021,.296,.325,h-.298)
        box('瓷砖',-1.722,-.251,h-.063,.184,3.483,.882,base=True)
        box('瓷砖',0,1.369,h-.061,3.608,.207,.876,base=True)
        box('檐口',0,1.368,h+.811,3.618,.242,.054,base=True)
        solid(-1.722,-.251,.18,3.481)
        solid(0,1.369,3.621,.212)
        solid(1.725,-1.64,.182,.758)
        tube('门厅铝',(-1.708,-1.914,h+1.034),(-1.708,1.358,h+1.034),.033,N=9)
        tube('门厅铝',(-1.708,1.358,h+1.034),(1.781,1.358,h+1.034),.033,N=9)
        for x,y in [(-1.708,-1.43),(-1.71,.016),(-1.71,1.358),(-.39,1.358),(.948,1.358)]:
            tube('铝',(x,y,h+.818),(x,y,h+1.036),.022,N=8)
        # Solid, smoothly sloping cheek walls under tubular handrails.
        def side_wall(xa,xb,za,zb,side,lower=False):
            yy=side*(w*.5+.083)
            a,b=yy-.078,yy+.078
            p=(xa,a,za);q=(xb,a,zb);r=(xb,b,zb);s=(xa,b,za)
            def trim(t,n):return (t[0],t[1],t[2]+n)
            def slab(tag,lo,hi,colour):
                pts=[trim(x,lo) for x in (p,q,r,s)]
                up=[trim(x,hi) for x in (p,q,r,s)]
                for j in range(4):
                    t=(j+1)%4
                    face(tag,[pts[t],pts[j],up[j],up[t]],t=colour)
                face(tag,up[::-1],t=colour)
                face(tag,pts,t=colour*.756)
            top=.577 if lower else .83
            slab('瓷砖',-.437,top,1)
            slab('檐口',top,top+.044,.957)
            tube('门厅铝',(xa,yy,za+1.034),(xb,yy,zb+1.034),.035,N=9,caps=True)
            for j in range(max(1,round((xb-xa)/.916))):
                u=j/max(1,round((xb-xa)/.916))
                x=mix(xa,xb,u);z=mix(za,zb,u)
                col('铝',x,yy,z+top,.022,1.042-top,8)
            if lower:
                tube('门厅铝',(xa,yy,za+.775),(xb,yy,zb+.775),.019,N=8)
            hitline((xa,yy),(xb,yy),.146)
        x=1.799
        for j in range(1,30):
            z=h-j*height
            dw=1.457 if j==15 else run
            u=x+dw/2
            box('灰泥',u,0,z-.317,dw+.004,w+.02,.276,.902,base=True)
            box('基石',u,0,z-.041,dw+.023,w+.023,.041,base=True)
            box('支架',x+dw-.027,0,z,.024,w-.04,.004)
            step(u,0,dw+.001,w+.009,z)
            x+=dw
        knots=[(1.799,h),(1.799+14*run,h-15*height),(1.799+14*run+1.457,h-15*height),(x,.119)]
        for j,((x1,h1),(x2,h2)) in enumerate(zip(knots,knots[1:])):
            for side in [-1,1]:side_wall(x1,x2,h1,h2,side,j==2)
            face('灰泥',[(x1,-w*.51,h1-.417),(x2,-w*.51,h2-.417),(x2,w*.51,h2-.417),(x1,w*.51,h1-.417)],t=.762)
        for s in (-1,1):
            xx=knots[1][0]+.316
            box('灰泥',xx,s*1.168,.02,.34,.357,knots[1][1]-.316)
            tube('门厅铝',(x,s*1.369,.654),(x,s*1.369,1.159),.034,N=9)
        xp=knots[1][0]+.726
        box('支架',xp,1.467,h-15*height-.221,1.092,.051,.664)
        box('空调机身',xp,1.503,h-15*height-.193,1.021,.024,.598)
        for j in range(5):
            box('线脚',xp-.051,1.527,h-15*height+.246-.07*j,.596+.056*(j%3),.017,.009)
        for s in (-1,1):
            box('瓷砖',x-.096,s*1.374,.048,.239,.201,.739)
            box('檐口',x-.096,s*1.374,.787,.292,.251,.061,base=True)

def kitchen_return(glazing):
    # The north elevation steps back toward the west. The shallow roof in
    # front of the sign is separate from the long, raised return behind it.
    with group('16  食堂 · 北侧退台和东门',RES,*P(560.26,331.74)):
        def span(u,v,p,q,h,base=0):
            w=(p-u)*S;d=(q-v)*S
            x=((u+p)/2-560.26)*S;y=((v+q)/2-331.74)*S
            foundation(x,y,w,d,h,base=base,foot='褐砖')
        # Avoid identical roof planes at the joins.
        span(560.23,306.3,576.4,331.85,12.308)
        span(576.19,309.79,594.25,331.91,12.271)
        span(594.04,313.27,610.98,331.86,12.253)
        span(610.82,317.01,627.69,342.31,12.228)
        span(613.4,342.07,628.83,359.1,12.196)
        for u,v,p in [(560.3,306.3,576.4),(576.23,309.79,594.21),
                      (594.08,313.27,610.92),(610.87,317.01,627.63)]:
            with at(((u+p)*.5-560.26)*S,(v-331.74)*S,0,pi):
                for j in range(3):
                    for x in (-1.852,1.852):
                        glazing(x,0,1.188+3.819*j,2.145,2.14,'plain',j==1 and x>0,.877)
            if u<610:
                with at(((u+p)*.5-560.26)*S,.065):
                    for x in (-1.705,1.705):
                        narrow_light(x,.018,10.601,2.315,1.003,3)
        with at((627.69-560.26)*S,(329.66-331.74)*S,0,-pi/2):
            for i in (-4.594,-2.774,3.619,5.093):
                for h in (1.203,5.101,9.024):
                    narrow_light(i,.008,h,1.029,2.13,2)
            glazed_entry(.147,.031,.191,3.863,3.115,4)
            stoop(.147,.006,4.81,1)
            box('檐口',.116,.71,3.52,5.281,1.534,.219,base=True)
            for x in (-.916,1.212):
                for h in (5.101,9.024):narrow_light(x,0,h,1.487,2.13,2)
        with at((628.83-560.26)*S,(350.56-331.74)*S,0,-pi/2):
            for j in range(3):
                for x in (-2.63,0,2.63):glazing(x,0,1.22+j*3.77,1.569,2.143,'plain',False,.844)
        # High white end panel and glazed ground floor on the approach.
        with at((621.17-560.26)*S,(359.1-331.74)*S):
            for j,letter in enumerate('餐厅'):
                sign(letter,1.572,1.431,.579,.083,9.226-2.016*j,'gold')
            glazed_entry(.125,.028,.178,4.031,3.014,4)
            stoop(.125,.012,4.926,1)
            box('檐口',.102,.594,3.532,5.283,1.343,.229,base=True)
            for x in (-2.943,3.023):
                for z in (1.106,4.568):narrow_light(x,.029,z,.611,2.06,1)
        for x in (3.433,16.473,29.092):
            box('机座',x,-3.772,12.54,1.374,1.616,.183)
            col('保温层',x,-3.772,12.691,.343,1.106,14)
            col('铝',x,-3.772,13.79,.49,.113,16,r2=.417)
        for v in (1.332,11.429):
            col('窗框',32.915 if v>9 else 32.351,v,.29,.068,11.59,8)


def canteen(glazing,close_room):
    kitchen_wing(glazing)
    kitchen_return(glazing)
    with group('16  食堂 · 二层大厅及排风机',RES,*P(586.865,369.64)):
        w=53.35*S;d=75.91*S;y=d/2
        foundation(0,0,w,d,9.74,foot='褐砖')
        rooftop_bank()
        # The low roof meets the taller service strip at one side.
        for v in seql(-17.917,17.964,22):
            box('缝',2.244,v,9.968,20.538,.024,.012,.728)
        for x in (-5.48,1.92,9.34):
            box('机座',x,-.014,9.971,.028,d-.415,.009)
        with at(w*.5,0,0,-pi/2):
            # Narrow gap between the east stair tower and the round bay.
            for x in (-2.887,-1.039,.809,2.657,4.505):
                for z in (1.084,5.582):narrow_light(x,.029,z,1.151,2.479,2)
        # Windows to the side of the external stair.
        for x in (6.792,9.132,11.47):
            narrow_light(x,y+.011,1.046,1.175,2.662)
            narrow_light(x,y+.011,5.548,1.175,2.662)
    with group('16  食堂 · 南面门廊与内凹窗',RES,*P(577.13,414.09)):
        # The top landing is flush with the east end of this projection.
        w=16.17;y=0
        foundation(0,-1.602,w,3.204,9.717,foot='褐砖',cap=False)
        box('檐口',0,.023,9.696,w+.119,.27,.584,base=True)
        box('防水层',0,-1.568,9.716,w-.106,3.055,.237)
        box('檐口',w/2,-1.641,9.699,.224,3.318,.556)
        for x,width in ((-7.12,.582),(-5.37,1.67),(-3.212,1.671),(-1.568,.551)):
            for z in (1.001,5.667):narrow_light(x,.015,z,width,2.344,1 if width<1 else 2)
        # Deep opening behind the upper guard rail, clearly visible from 25.
        q=3.164
        glazed_entry(q,.035,.335,6.113,3.501)
        stoop(q,0,7.127)
        box('瓷砖',q,.403,4.082,7.958,1.012,.368,base=True)
        wall('门厅玻璃',q-3.327,.049,q+3.327,.049,4.454,3.654,.694)
        for x in seql(q-3.308,q+3.308,7):box('暗框',x,.099,4.493,.057,.081,3.626)
        for z in (4.517,5.492,7.256,8.073):box('暗框',q,.109,z,6.677,.097,.057)
        for s in (-1,1):
            box('瓷砖',q+3.561*s,.351,4.21,.473,.814,4.263,base=True)
            box('瓷砖',q+3.561*s,.297,.019,.478,.691,4.128,grad=.68)
            solid(q+3.561*s,.321,.499,.741)
        box('瓷砖',q,.31,8.064,7.689,.891,1.781,base=True)
        for x in seql(q-3.274,q+3.274,12):col('门厅铝',x,.649,4.422,.022,1.113,7)
        for z in (4.73,5.24,5.535):tube('门厅铝',(q-3.365,.649,z),(q+3.365,.649,z),.026,N=8)
        for x in (-7.916,7.754):
            col('窗框',x,.118,.354,.067,9.33,9)
            tube('窗框',(x,.119,.422),(x,.329,.143),.066,N=9)
    curved_hall(close_room)
    dining_steps()


def art_hall(glazing):
    # The east roof is higher. The southern elevation has six tall bays
    # looking onto the flag plaza, five low ones and a small end return.
    with group(label(21),SPORT,*P(576.10,446.72)):
        d=18.32;y=d/2
        left=-18.124;right=18.157;seam=-.369
        wing=(left+seam)*.5
        foundation(wing,0,seam-left,d-.034,4.673,foot='褐砖')
        foundation((right+seam)*.5,0,right-seam,d,6.298,foot='褐砖')
        # A narrow raised equipment strip projects above the lower west roof.
        box('瓷砖',left+2.168,-1.151,4.881,4.332,16.011,.986,grad=.872)
        box('檐口',left+2.168,-1.146,5.863,4.498,16.166,.144,base=True)
        box('防水层',left+2.168,-1.139,6.006,4.268,15.913,.036)
        for i in (-4.236,1.432,6.019):
            col('机座',left+1.294,i,6.039,.216,.176,13)
            col('屋面风管',left+1.294,i,6.212,.178,.329,13)
        # Flush roof seams and a slightly raised, dark perimeter upstand.
        for a,b,h,n,off in ((left,seam,4.673,12,.016),(seam,right,6.298,14,0)):
            for k in range(1,n):
                x=mix(a,b,k/n)
                box('缝',x,0,h+.228,.018,d-.39,.01,.84)
            for s in (-1,1):
                box('机座',(a+b)*.5,s*(y-.157-off),h+.273,b-a-.074,.087,.222)
            for x in (a+.157,b-.157):
                box('机座',x,0,h+.274,.087,d-.309,.221)
            for z in (.466,h-.356):
                box('线脚',(a+b)*.5,y+.022-off,z,b-a,.043,.022,.821)
            for x in seql(a+.33,b-.33,8):
                box('线脚',x,y+.023-off,.447,.016,.047,h-.637,.811)
        for i,x in enumerate(seql(-14.771,-1.79,5)):
            glazing(x,y-.017,1.074,1.873,2.178,'plain',False,.846 if i%2 else .937)
            box('窗框',x,y+.102,2.672,1.876,.063,.056)
            if i in (0,1):place('外墙 · 空调室外机',x-.473,y-.007,.209,0,(1.074,1.045,1.178))
        for i,x in enumerate(seql(1.212,16.552,6)):
            glazing(x,y,.891,1.977,3.586,'plain',False,.823 if i%2 else .926)
            box('窗框',x,y+.092,3.542,2.011,.086,.077,base=True)
            box('暗框',x,y+.104,3.009,1.971,.061,.047,base=True)
            for j in (-1,1):
                t=x+1.063*j
                box('灰泥',t,y+.083,.766,.076,.156,3.851,base=True)
            if i in (0,5):place('外墙 · 空调室外机',x-.527,y+.01,.151,0,(1.074,1.073,1.056))
        with at(a=pi):
            for x in seql(-16.585,-1.228,6):glazing(x,y,.994,1.909,3.46,'plain')
            for x in seql(1.925,16.289,5):glazing(x,y-.017,.986,1.776,2.432,'plain')
        with at(left,0,0,pi/2):
            for x in (-7.584,-4.655,4.655,7.584):
                glazing(x,.013,1.062,1.782,2.337,'plain')
            glazed_entry(0,.038,.187,5.115,2.822,6)
            stoop(0,.015,6.148,1)
            box('檐口',0,.811,3.313,7.027,1.824,.252,base=True)
        with at(right,0,0,-pi/2):
            for x in (-7.889,-5.88,5.88,7.889):
                glazing(x,.009,.921,1.453,3.241,'stair')
            glazed_entry(0,.087,.334,7.374,3.392,8)
            stoop(0,.005,9.667,2,1.503)
            for s in (-1,1):
                for x in (3.872,4.883):
                    box('瓷砖',x*s,.318,.021,.287,.735,5.917,grad=.839)
                    box('褐砖',x*s,.341,.036,.313,.736,.423)
                    solid(x*s,.309,.29,.72)
                narrow_light(4.387*s,.287,1.004,.653,2.446,1)
            box('瓷砖',0,.636,3.729,10.171,1.472,2.108,base=True)
            box('檐口',0,1.314,3.675,10.244,.201,.107,base=True)
            box('檐口',0,1.225,5.842,10.153,.371,.066,base=True)
            box('暗框',0,1.331,3.644,7.223,.079,.033)
            for x in seql(-4.296,4.296,7):
                box('线脚',x,1.38,3.836,.012,.021,1.967)
            for j,x in enumerate((-2.912,0,2.912)):
                sign('艺术厅'[j],1.589,1.347,x,1.376,4.173,'bronze',depth=.061)
            for x in (-2.771,0,2.771):
                col('铝',x,.813,3.689,.144,.051,11)
                col('路灯',x,.813,3.667,.097,.022,11)
            for x in (-8.914,8.914):
                col('窗框',x,.093,.212,.057,6.072,10)
                for z in seql(.743,5.866,5):box('铝',x,.1,z,.165,.211,.037)
        for x in (-17.759,-.663,17.761):
            col('窗框',x,y+.169,.257,.069,6.121 if x>0 else 4.511,10)
            for z in (1.556,3.037,4.415):box('支架',x,y+.163,z,.203,.21,.049)
            tube('窗框',(x,y+.166,.354),(x,y+.353,.151),.072,N=10)

def gym_front(vault,front):
    # Ribbed white barrel vault, openwork over the entrance, turned corner
    # caps, and a curved soffit in front of a recessed glass lobby.
    t=21.573
    for j in range(64):
        a=-15.686+j*.4901875;b=a+.4901875
        face('弧顶白板',[(a,t,9.621),(b,t,9.621),vault(b,t,-.047),vault(a,t,-.047)],
             uvrect(.094,.76),.938+.018*(j%3))
        tube('檐口',(a,t+.008,9.704),vault(a,t+.008,-.103),.017,N=5)
        tube('锈钢',vault(a,t,.037),vault(b,t,.037),.088,N=9)
    for side in (-1,1):
        xp=side*11.703
        # Vertical window set into a tiled tower on each side.
        box('瓷砖',xp,21.487,.014,5.873,1.733,10.557,grad=.752)
        box('褐砖',xp,21.51,.024,5.918,1.802,.794)
        solid(xp,21.523,5.92,1.794)
        xg=side*11.693
        wall('侧边玻璃',xg-.572,22.376,xg+.572,22.376,.704,8.943,.966)
        for i in range(7):
            box('暗框',xg,22.407,.77+i*1.47,1.173,.039,.037)
        for s in (-1,1):
            bx=xg+s*1.753
            box('瓷砖',bx,22.42,.752,2.338,.209,9.283,grad=.937)
            box('窗框',xg+s*.561,22.418,.731,.063,.114,9.113)
            for z in (3.432,3.718,7.457,7.582,9.814):
                box('线脚',bx,22.536,z,2.351,.027,.025,.823)
            for z in (3.56,7.496,9.827):
                box('檐口',bx,22.498,z,2.353,.126,.063,base=True)
        box('檐口',xp,21.618,10.074,5.82,1.841,.268,base=True)
        box('瓷砖',xp,21.62,10.318,5.373,1.806,.428,base=True)
        for i,(z,r0,r1,h,k) in enumerate(((10.52,1.293,1.304,.113,'灰泥'),
                (10.617,1.245,1.361,.246,'瓷砖'),(10.824,1.351,2.592,.639,'檐口'),
                (11.463,2.592,2.863,.124,'瓷砖'),(11.587,2.863,2.843,.098,'板岩'))):
            col(k,xp,21.977,z,r0,h,32,.984,r2=r1)
        col('檐口',xp,21.977,11.674,2.529,.062,32)
        # The inner solid jambs meet the outer towers with two setbacks.
        for mid,w,yf,hi in ((9.577,2.533,23.772,8.847),(10.891,.701,23.318,9.121)):
            x=side*mid
            d=yf-21.047
            box('瓷砖',x,yf-d/2,.024,w,d,hi,grad=.791)
            solid(x,yf-d/2,w,d+.043)
            box('褐砖',x,yf-d/2,.024,w+.064,d+.057,.824)
            for z in (3.429,3.64,7.556,7.782):
                box('线脚',x,yf+.014,z,w+.014,.032,.027,.817)
                box('线脚',x+w*side*.5,yf-d/2,z,.027,d,.024,.916)
            box('檐口',x,yf-d/2,hi-.116,w+.173,d+.153,.154,base=True)
            if w>1:
                for off in (-.592,.615):box('线脚',x+off,yf+.018,.872,.021,.052,7.887,.841)
        col('窗框',side*14.94,21.168,.451,.071,10.17,10)
        for z in seql(.568,9.768,7):box('支架',side*14.94,21.174,z,.223,.379,.056)
        for i in range(3):
            x=(5.699+1.061*i)*side;y=22.986
            solid(x,y,.926,.941)
            col('台阶红石',x,y,.375,.486,.379,23)
            col('前厅米黄',x,y,.754,.419,5.621,27,r2=.407)
            for z in (.778,2.454,4.724,6.013):col('线脚',x,y,z,.427,.032,23)
            col('前厅米黄',x,y,6.048,.476,.243,23)
    # A row of narrow rectangular openings is set behind the curved band.
    wall('暗框',-10.016,21.694,10.016,21.694,7.973,1.914,.678)
    box('瓷砖',0,21.969,9.489,21.703,.836,.588,base=True)
    box('檐口',0,22.43,9.978,21.742,.142,.146,base=True)
    box('檐口',0,22.316,9.237,21.643,.526,.238,base=True)
    for x in seql(-9.917,9.917,22):
        box('瓷砖',x,22.054,7.977,.536,.819,1.543,base=True)
    box('瓷砖',0,22.159,8.126,20.883,.814,.197)
    def outer(x,z,f=0):
        bow=1-(x/10.413)**2
        return (x,23.593+.78*bow+f,z+.303*bow)
    for i in range(44):
        a=-10.413+i*20.826/44;b=a+20.826/44
        for k,lo,hi,ofs in [('瓷砖',6.241,8.024,0),('檐口',6.183,6.449,.07),
                             ('线脚',6.634,6.663,.018),('线脚',7.434,7.481,.014),
                             ('檐口',7.529,7.618,.063),('线脚',7.741,7.776,.021)]:
            face(k,[outer(a,lo,ofs),outer(b,lo,ofs),outer(b,hi,ofs),outer(a,hi,ofs)])
        face('灰泥',[(a,21.091,6.092),(b,21.091,6.092),outer(b,6.242),outer(a,6.242)],t=.827)
        face('檐口',[(a,21.091,8.514),(b,21.091,8.514),outer(b,8.024),outer(a,8.024)])
        tube('檐口',outer(a,8.018),outer(b,8.018),.075,N=6)
        if not i%4:tube('线脚',outer(a,6.457),outer(a,8.326),.011,N=4)
    box('阴缝',0,21.22,4.232,16.77,.379,1.954,.738,base=True)
    box('檐口',0,21.481,4.318,16.71,.107,.079,.773,base=True)
    for z in (4.527,5.901):box('线脚',0,21.447,z,16.772,.057,.033,.793)
    for j in range(-4,5):col('路灯',j*1.36,22.017,6.058,.115,.061,13)
    wall('门厅玻璃',-8.36,21.303,8.36,21.303,.645,3.711,.784)
    for j in range(3):
        for s in (-1,1):
            x=s*(5.335+1.11*j)
            box('门厅铝',x,21.376,.628,.073,.128,3.641,.751)
    for z in (.656,3.009,4.203):box('暗框',0,21.378,z,16.683,.153,.063)
    stoop(0,21.087,17.231,4,2.759,.39,.154)
    glazed_entry(0,21.333,.646,9.672,3.512,10)
    solid(0,21.209,16.721,.561)
    # The blade-like red hood appears above the glazed opening on both
    # elevations in the aerial series. The winter close-up shows gold lettering.
    mat('体育馆 · 红雨篷','ae3e39','chalk.jpg',3.6,.552,.133)
    def tip(x):return (x,23.495+.431*(1-(x/9.03)**2),9.997) if front else (x,24.478+.764*(1-(x/9.03)**2),9.655)
    for i in range(38):
        a=-9.03+18.06*i/38;b=a+18.06/38
        u=(a,21.648,10.388);v=(b,21.648,10.388)
        p,q=tip(a),tip(b)
        face('体育馆 · 红雨篷',[u,p,q,v],t=.942 if i%2 else 1)
        face('体育馆 · 红雨篷',[(p[0],p[1],p[2]-.182),(q[0],q[1],q[2]-.182),q,p],t=.836)
        if front:
            beam('檐口',p,q,.137,9.716,.329,.98,base=True)
        tube('体育馆 · 红雨篷',u,p,.021,N=4)
        if not i%4:
            tube('支架',(p[0],21.566,8.951),(p[0],p[1]-.131,p[2]-.049),.041,N=6)
    if front:
        for j,ch in enumerate('体育馆'):
            sign(ch,2.611,2.525,3.185*(j-1),21.632,11.297,'gold',depth=.089)
