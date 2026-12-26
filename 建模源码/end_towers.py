"""实验楼与 B 区东端。弧面采光窗、退入的梯间平台和浅色拱顶分别构造。"""
from finishes import *
import porches

mat('梯厅 · 靛蓝玻璃','305671',rough=.224,metal=.331,kind='glass')
mat('梯厅 · 浅色玻璃','517388',rough=.236,metal=.291,kind='glass')
mat('梯厅 · 幕墙框','b0bbc0',rough=.43,metal=.518)
mat('梯厅 · 背衬板','243945',rough=.554,metal=.234)
mat('梯厅 · 拱顶','edeade','chalk.jpg',2.292,.553,.186,norm=.138)
mat('梯厅 · 拱肋','deded3','chalk.jpg',2.167,.387,.295)
mat('梯厅 · 楼板端面','e8e7de','grey_plaster.jpg',2.475,.779,norm=.096)

def bowed_glass(z,idx):
    # A run of eight flat panes set on a shallow arc. Overlapping aluminum
    # pressure plates are modelled separately from their shadow gaps.
    def point(t,offset,height):
        return (2.327*t,.085+.327*(1-t*t)+offset,z+height)
    for j in range(8):
        a=j*.25-1;b=a+.25
        m='梯厅 · 浅色玻璃' if (idx*5+j)%7 in (1,2) else '梯厅 · 靛蓝玻璃'
        for z0,z1 in ((0,.421),(.423,2.14),(2.142,2.527)):
            face(m,[point(a,0,z0),point(b,0,z0),point(b,0,z1),point(a,0,z1)],t=.925 if z0>.5 else 1.)
        for v in (0,.423,2.14,2.527):
            beam('梯厅 · 幕墙框',point(a,.029,v),point(b,.029,v),.049,z+v-.021,.044,base=True)
        for h in (-.148,2.571):
            beam('外挑托板',point(a,-.126,h),point(b,-.126,h),.402,z+h,.114,base=True)
        for h in (-.031,2.533):
            beam('暗框',point(a,.021,h),point(b,.021,h),.09,z+h,.035)
        if j in (0,7):
            x=-2.317 if not j else 2.317
            box('梯厅 · 背衬板',x,.044,z,.049,.158,2.554)
    for j in range(9):
        x,y,_=point(-1+.25*j,.026,0)
        box('梯厅 · 幕墙框',x,y,z-.023,.091 if j%2==0 else .045,.091,2.613)

def barrel(z,depth):
    # The axis runs from the east wall *back* along the teaching block.
    # White metal sections meet at a low ridge. There is no glazed dome.
    w=2.741
    def sect(a,t,o=0):
        phi=(a-.5)*1.792
        radius=w/sin(.896)
        return ((radius+o)*sin(phi),t,z+radius*(cos(phi)-cos(.896))+o*cos(phi))
    back=.12-depth
    front=.077
    for j in range(28):
        a=j/28;b=(j+1)/28
        face('梯厅 · 拱顶',[sect(a,front),sect(b,front),sect(b,back),sect(a,back)],t=.958 if j%5==1 else .988)
        for y in (front,back):
            face('柱面仿石',[(0,y,z-.028),sect(a,y),sect(b,y)])
        if j%2==0:tube('梯厅 · 拱肋',sect(a,front,.019),sect(a,back,.019),.017,N=6)
    for n in (0,.25,.5,.75,1.):
        y=mix(front+.025,back-.031,n)
        chain('梯厅 · 拱肋',[sect(j/28,y,.051) for j in range(29)],.048 if n in (0,1) else .022,7)
    for side in (-1,1):
        box('外挑托板',side*w,(front+back)/2,z-.038,.154,front-back+.086,.114,base=True)
    for k,dy,h,w0 in [('檐口',.138,.186,5.694),('灰泥',.162,.086,5.63),('铝',.193,.042,5.72)]:
        box(k,0,dy-.041,z-h*.86,w0,dy*1.48,h,base=True)

def curved_return(u,v,r,height,forward,exposed):
    # A plain curved cheek turns around the stair, behind the open landings.
    # Local x points east; the return is north of 05 and south of 02.
    with at(*P(u,v)):
        shape=[(r*cos(j*pi/44),forward*r*sin(j*pi/44)) for j in range(23)]
        for j,(p,q) in enumerate(zip(shape,shape[1:])):
            pts=(p,q) if forward<0 else (q,p)
            wall('瓷砖',*pts[0],*pts[1],.03,height,cols=(.786,.786,.985,.985))
            face('防水层',[(0,0,height+.026),(*pts[0],height+.026),(*pts[1],height+.026)],
                 [(0,0),(pts[0][0]/4,pts[0][1]/4),(pts[1][0]/4,pts[1][1]/4)])
            hitline(p,q,.111)
            for m,z,w,h in [('楼脚拉毛',.011,.116,.474),('外墙竖缝',3.622,.073,.066),
                             ('檐口',height-.197,.231,.146),('瓷砖',height-.052,.112,.517),
                             ('檐口',height+.435,.229,.081)]:
                beam(m,p,q,w,z,h,base=m=='檐口')
            if j in (2,12,20):
                col('外墙竖缝',*p,.483,.014,height-.701,5)
        # The three flat edge faces are closed below the outside membrane.
        wall('瓷砖',0,forward*r,0,0,.014,height)
        wall('瓷砖',0,0,r,0,.014,height)
        for j in range(19):
            x=(j+.5)*r/19.
            y=sqrt(r*r-x*x)
            solid(x,forward*y/2,r/19+.007,y)
        # The small straight return beside the landing has a dark metal handrail.
        if exposed:
            for x in seql(0,r,10):box('铝',x,0,height+.028,.046,.047,.893)
            for zz in (.489,.908):box('支架',r/2,0,height+zz,r+.12,.068,.049)

def pavilion(code,u0,u1,vc,width,levels,glazing):
    # A full-height stair tower observed on 05. The southern element is its
    # provisional four-storey counterpart at the other end of the facade.
    north=code==5
    s=1 if north else -1
    d=(u1-u0)*S;half=width*S/2;rise=3.769
    top=levels*rise+1.753
    with group(f'{code:02d}  东端 · 弧面梯厅与拱顶',ACA,*P(u1,vc),-pi/2):
        foundation(0,-d/2,2*half,d,top,foot='楼脚拉毛')
        # Entrance behind a deep white lintel. Only the visible street side
        # carries the projecting curtain wall and narrower side lights.
        with at(0,.013):
            porches.stoop(0,.003,5.411,3,1.413,.33,.147,'走廊水刷石')
            porches.glazed_entry(0,.021,.479,4.358,2.905,4,True,'铝')
            for t in (-1,1):
                box('灰泥',t*2.435,.147,.036,.384,.343,3.391,grad=.746)
                box('楼脚拉毛',t*2.435,.137,.012,.444,.399,.535)
            box('檐口',0,.885,3.42,5.549,1.798,.236,base=True)
            box('檐板暗边',0,.901,3.655,5.582,1.832,.061)
            for x in (-1.691,0,1.691):disk('路灯',x,1.184,.092,3.417,n=14)
        for i in range(levels):
            z=.814+rise*i
            if i:bowed_glass(z-.135,i)
            for t in (-1,1):
                glazing(t*(half-.703),.021,z+.246,.752,1.878,'eu_plain',False,.731)
                box('外墙竖缝',t*(half-.721),.023,z+2.449,1.211,.034,.023)
        for t in (-1,1):
            box('瓷砖',t*(half-.07),.01,.008,.19,.172,top+.306,grad=.85)
            box('瓷砖',t*2.505,.096,3.768,.263,.215,top-3.411,grad=.839)
            box('外墙竖缝',t*2.643,.133,3.892,.041,.073,top-3.681)
            box('檐口',t*2.51,.138,top+.302,.371,.383,.079,base=True)
        for h in (.226,.869,1.61):
            box('外墙竖缝',0,.022,top-h,4.986,.085,.026)
        box('瓷砖',0,.068,top-1.361,4.911,.186,1.727,base=True)
        barrel(top+.317,d)
        # Open landings and solid spandrels immediately behind the east tower.
        # Platform edges stay below each window. A ribbed parapet crowns the top.
        with at(s*(half+.931),-.012):
            foundation(0,-d*.5-1.006,1.927,d-1.967,top-.737,foot='楼脚拉毛')
            for i in range(levels):
                z=i*rise+.168
                box('梯厅 · 楼板端面',0,-.948,z,1.919,2.092,.222,base=True)
                box('瓷砖',0,.023,z+.209,1.948,.189,.733)
                box('檐口',0,.066,z+.934,1.979,.218,.067,base=True)
                wall('深窗',-.65,-1.944,.647,-1.944,z+.548,2.186)
                for x in (-.668,0,.668):box('窗框',x,-1.907,z+.502,.061,.054,2.251)
                for h in (.533,2.168,2.731):box('窗框',0,-1.89,z+h,1.361,.061,.044)
            box('瓷砖',0,-.944,top-.874,1.971,2.127,.354,base=True)
            box('瓷砖',s*.853,-.949,.017,.239,2.147,top-.786,grad=.771)
            solid(0,-.84,1.951,2.248)
            for x in seql(-.838,.812,7):
                box('铝',x,.059,top-.571,.047,.052,.814)
            box('铝',0,.057,top+.203,1.842,.058,.071)
        with at(s*(half+1.917),-d*.5-.911,0,-s*pi/2):
            for k in range(1,levels):
                glazing(-s*1.521,.013,.923+rise*k,1.285,2.236,'plain')
        # Rear windows are only exposed above the lower roof of the main block.
        with at(0,-d,0,pi):
            box('暗框',0,.031,top-1.141,3.517,.083,.694)
            for j in range(6):box('铝',0,.093,top-1.088+j*.111,3.592,.057,.039)
    r=(4.581 if north else 3.679)
    v=vc-s*(half+1.812)/S
    with group(f'{code:02d}  东端 · 转角楼梯外壁',ACA):
        curved_return(u0,v,r,top-1.582,-s,True)
        # Link the quarter turn to the main block without a collision gap.
        with at(*P(u0+.041,v)):
            box('瓷砖',-.271,.531*s,0,.594,1.539,top-1.437)
            solid(-.271,.531*s,.596,1.54)
            for zz in (3.724,7.491,11.281):
                box('檐口',-.118,0,zz,.453,.817,.126)
