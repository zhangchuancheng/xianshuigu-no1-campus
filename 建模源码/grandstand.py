"""田径场西侧看台。侧台的三色分区和正面开间参考 2020 年跑操航拍 24:22–24:34。
走道和梯段的具体尺度为估算。坐标 x 向北、y 向东，正面朝田径场。
"""
from finishes import *

EDGE=72.248
PORTAL=11.04
HALF=1.61
WING=PORTAL+HALF
CENTER=PORTAL-HALF
DECK=3.24
RISE=.274
BACK=DECK+RISE*8
Y0=3.964
PITCH=.979
FRONT=5.978
FASCIA='看台 · 豆沙红'
SAND='看台 · 暖黄'
MINT='看台 · 水绿'
BLUE='看台 · 灰蓝'
RENDER='看台 · 仿石灰'
GATE='看台 · 铸铁'
RECESS='看台 · 门洞'
CAP=mat('看台 · 绛红挑檐','833b45','chalk.jpg',1.328,.456,norm=.073)
SLATE=mat('看台 · 侧台分步','a4aea9','chalk.jpg',1.323,.811,norm=.14)
GUTTER=mat('看台 · 雨沿','7b6668',rough=.436,metal=.44)
for k,v in [(SAND,'d5b557'),(MINT,'64b09a'),(BLUE,'5678a0'),(FASCIA,'ba697c')]:
    mat(k,v,'chalk.jpg',1.46,.77,norm=.17)
mat(RENDER,'acaea3','grey_plaster.jpg',1.64,.836,norm=.181)
mat(GATE,'49514c',rough=.488,metal=.35)
mat(RECESS,'25302e','grey_plaster.jpg',1.74,.9)

def base_window(x,y,z,w,h,n=3,barred=False):
    with at(x,y,z):
        box('暗框',0,.016,-.064,w+.182,.046,h+.128,.849)
        wall('门厅玻璃',-w*.5,.058,w*.5,.058,.0,h,.838)
        for j in range(n+1):
            xx=(j/n-.5)*w
            box('窗框',xx,.083,0,.046,.057,h,.892)
        for a in (0,h*.727,h):
            box('窗框',0,.091,a-.017,w+.083,.07,.043,.911)
        box('檐口',0,.137,-.101,w+.233,.267,.081,.893,base=True)
        if barred:
            for u in seql(-w*.52,w*.52,round(w/.135)+1):
                box(GATE,u,.173,-.063,.019,.021,h+.14,.791)
            for v in (.137,h-.264):box(GATE,0,.186,v,w+.272,.029,.031)

def storage_door(x,y,w=2.244,h=2.301):
    with at(x,y,.127):
        box('阴缝',0,.021,0,w+.218,.05,h+.093,.681)
        for side in (-1,1):
            u=w*.249*side
            box(GATE,u,.089,0,w*.49,.087,h,.972 if side>0 else .943)
            box('板岩',u,.133,.237,w*.423,.028,.532,grad=.841)
            wall('门厅玻璃',u-w*.218,.164,u+w*.218,.164,.911,h-1.072,.837)
            for z in (.184,.87,1.751,h-.141):
                box('暗框',u,.172,z,w*.479,.053,.062,.931)
            for i in range(6):
                b=u+w*(i/5-.5)*.421
                box('支架',b,.218,.957,.018,.026,h-1.088,.819)
            for i in range(5):
                box('暗框',u,.159,.344+i*.073,w*.36,.053,.026,.86)
            for z in (.319,1.931):
                box('支架',side*w*.48,.133,z,.052,.044,.12)
            tube('铝',(side*.109,.225,.851),(side*.109,.225,1.157),.016,N=6)
        for s in (-1,1):
            box('窗框',s*(w*.5+.077),.113,-.027,.12,.232,h+.138,base=True)
        box('窗框',0,.102,h+.015,w+.262,.232,.127,base=True)

def exterior_base():
    # Actual voids in the lower range. The balustrade on the level above
    # does not have an invisible wall descending across the entrance.
    for lo,hi in [(-EDGE,-WING),(-CENTER,CENTER),(WING,EDGE)]:
        width=hi-lo;u=(lo+hi)*.5
        box('瓷砖',u,0,.022,width,10.734,2.986,grad=.84)
        box('勒脚',u,0,.024,width+.029,10.785,.486)
        box(RENDER,u,5.382,.117,width,.041,.324,.815)
        box('阴缝',u,5.426,.456,width,.072,.063,.899)
        box('檐口',u,.291,2.998,width,11.414,DECK-2.998,base=True)
        step(u,0,width+.016,10.752,DECK)
        step(u,5.667,width+.014,.686,DECK,overhead=True)
        solid(u,5.338,width+.021,.218,'lowerPier')
        count=6 if lo==-CENTER else 16
        # The two central doorways are flanked by two pairs of windows.
        # The side bays alternate single doors, paired doors and openings.
        for j in range(count):
            px=lo+(j+.5)*width/count
            k=j if u>=0 else count-1-j
            if lo==-CENTER:
                px=(-7.279,-4.363,-1.487,1.472,4.386,7.295)[j]
                if j in (2,3):
                    storage_door(px,5.381,1.414 if j==2 else 1.848,2.285)
                else:base_window(px,5.381,1.119,1.831,1.222,2,True)
            elif k in ((0,1,2,3,5,6,8,10,12,13,15) if u>0 else (0,3,4,5,7,9,10,13,15)):
                storage_door(px,5.381,1.558 if k in (0,3,8,15) else 2.41)
            else:
                base_window(px,5.381,1.086,2.019,1.224,3,True)
            if (k+1)%3==0:
                with at(px,0,0,pi):base_window(0,5.379,1.788,1.781,.699,4,True)
            if k in (1,5,9,13):
                q=px-1.435
                col('窗框',q,5.517,.237,.061,2.797,10)
                tube('窗框',(q,5.517,.289),(q,5.673,.179),.06,N=9)
                for z in (.754,2.399):box('支架',q,5.533,z,.161,.204,.033,.869)
        for px in (lo+.108,hi-.108):
            box('灰泥',px,5.387,.165,.211,.123,2.827,grad=.809)
    box(RENDER,0,5.914,.008,EDGE*2+.271,1.093,.128)
    step(0,5.913,EDGE*2+.272,1.094,.136)
    for x in seql(.731-EDGE,EDGE-.731,80):
        box('阴缝',x,6.126,.135,.015,.624,.004,.809)
    # Pink tiled fascia, thin white coping, open handrail.
    box(FASCIA,0,FRONT-.079,2.841,EDGE*2+.396,.337,.662,base=True,grad=.872)
    box('檐口',0,FRONT-.074,3.503,EDGE*2+.426,.362,.059,base=True)
    box('檐口',0,FRONT+.005,2.8,EDGE*2+.409,.21,.045,base=True)
    for i in seql(.66-EDGE,EDGE-.66,74):
        box(FASCIA,i,FRONT+.095,2.861,.014,.015,.627,.773)
    for s in (-1,1):
        for x in (7.632,21.533,39.876,57.778):
            box('板岩',x*s,5.482,.108,.24,.14,.426,.797)
            box('阴缝',x*s,5.487,.527,.279,.166,.082,.861)
            tube('黑漆',(x*s-.055,5.543,.526),(x*s-.109,5.654,.216),.017,N=7)
    for x in seql(-EDGE,EDGE,90):
        col('铝',x,FRONT-.076,3.56,.024,.498,7)
    for z in (3.807,4.067):tube('铝',(-EDGE,FRONT-.077,z),(EDGE,FRONT-.077,z),.025,N=8)
    solid(0,FRONT-.051,EDGE*2+.485,.177,'upperRail')
    # Back retaining wall and outer lips. A narrow top walkway links all rows.
    box('灰泥',0,-5.184,.034,EDGE*2+.023,.557,BACK+.483,grad=.758)
    box(FASCIA,0,-5.101,BACK-.1,EDGE*2+.054,.482,.832,base=True)
    box('檐口',0,-5.103,BACK+.732,EDGE*2+.099,.536,.076,base=True)
    box('瓷砖',0,-4.432,3.187,EDGE*2,.98,BACK-3.187)
    step(0,-4.391,EDGE*2+.05,1.169,BACK)
    for x in seql(-EDGE,EDGE,71):col('铝',x,-5.097,BACK+.794,.022,.353,7)
    tube('铝',(-EDGE,-5.097,BACK+1.124),(EDGE,-5.097,BACK+1.124),.033,N=7)
    solid(0,-5.204,2*EDGE+.017,.662,'fence')
    for s in (-1,1):
        box('灰泥',s*EDGE,-.651,2.97,.177,8.885,2.812,base=True)
        solid(s*EDGE,-.672,.183,8.864,'fence')
        box('檐口',s*EDGE,-.683,5.781,.248,8.941,.092)
        for x in (19.13,36.451,56.26):
            col('窗框',s*x,-4.705,BACK,.064,2.978,10,r2=.036)
            col('暗框',s*x,-4.705,BACK,.086,.226,12)
            tube('窗框',(s*x,-4.705,BACK+2.912),(s*x,-4.102,BACK+2.807),.026,N=7)
            box('暗框',s*x,-4.158,BACK+2.675,.443,.19,.315,base=True)
            box('路灯',s*x,-4.052,BACK+2.704,.397,.051,.241,.929,base=True)
            solid(s*x,-4.701,.12,.122,'post')

def terrace_part(a,b,rows,dy,k,stairs=False):
    # Long painted terraces, separated by narrower stair flights. The pale
    # front edge casts a slight shadow across the vertical face of each row.
    if a>b:a,b=b,a
    mid=(a+b)*.5;w=(b-a)
    n=2 if stairs else 1
    for j in range(rows*n):
        y=Y0-(j+.5)*dy/n;h=DECK+(j+1)*RISE/n
        tile=('檐口' if rows==6 else SLATE) if stairs else k
        box(tile,mid,y,DECK-.056,w,dy/n-.001,h-DECK+.045,1.,grad=.752)
        box(tile,mid,y+.006,h-.023,w+.002,dy/n+.013,.024,.977+.014*(j%3),base=True)
        box('檐口' if rows==8 or stairs else SAND,mid,y+dy/(2*n)+.011,h-.028,w-.01,.032,.029,.932,base=True)
        box('线脚' if stairs else tile,mid,y+dy/(2*n)-.046,h+.001,w-.015,.029,.004,.797)
        if not stairs:
            box(tile,mid,y+dy/(2*n)+.003,h-.231,w-.025,.008,.193,.962 if j%2==1 else .927)
            m=max(1,round((b-a)/1.04))
            for u in range(1,m):
                x0=a+(b-a)*u/m
                box('阴缝',x0,y,h+.001,.007,dy*.91,.002,.887)
        step(mid,y,w+.012,dy/n+.009,h)

def tiers():
    for s in (-1,1):
        for i,(lo,hi,k) in enumerate(((12.65,14.17,None),(14.17,27.76,BLUE),
                            (27.76,29.184,None),(29.184,47.816,MINT),
                            (47.816,49.259,None),(49.259,EDGE-1.716,SAND),(EDGE-1.716,EDGE-.099,None))):
            terrace_part(lo*s,hi*s,8,PITCH,k,k is None)
        terrace_part(s*8.109,s*9.395,6,.793,None,True)
    terrace_part(-8.109,8.109,6,.793,SAND)

def entrance(s):
    # Entrance tunnel at the bottom, walkway above it, and a real stepped
    # passage up to the rear aisle. Both surfaces can be walked independently.
    x=s*PORTAL
    w=2*HALF;run=.264;steps=29;stair_start=3.967
    edge=stair_start-steps*run
    def z(j):return .136+(BACK-.136)*j/steps
    box('石灰',x,4.924,2.984,w+.01,2.154,DECK-2.984,base=True)
    step(x,4.928,w+.008,2.164,DECK,overhead=True)
    box('混凝土',x,4.711,.026,w,1.441,.106)
    step(x,4.711,w,1.448,.132)
    box('檐口',x,3.895,DECK,.113+w,.125,.211,.895)
    for h in (.298,.594,1.041):tube('铝',(x-HALF,3.91,DECK+h),(x+HALF,3.91,DECK+h),.029,N=8)
    for j in seql(-HALF,HALF,5):col('铝',x+j,3.91,DECK+.167,.026,.874,7)
    solid(x,3.912,w+.01,.123,'upperRail')
    for j in range(steps):
        u=j+1;y=stair_start-(j+.5)*run;h=z(u)
        box('灰泥',x,y,.002,w,run,h-.031,grad=.629)
        box(RENDER,x,y+.006,h-.032,w+.01,run+.016,.032,base=True)
        box('檐口',x,y+.093,h,w-.259,.019,.004,.922)
        step(x,y,w-.003,run+.009,h)
    length=edge+4.942
    box(RENDER,x,edge-length/2,3.089,w+.031,length+.008,BACK-3.089)
    step(x,edge-length/2,w+.031,length+.009,BACK)
    # The exposed concrete cheek and the railing at the rear follow different
    # slopes. Leave the upper exit clear on the coloured-terrace side.
    for j in (-1,1):
        xx=x+j*.979*HALF
        far=j==s
        stop=-3.187 if far else -4.905
        box('灰泥',xx,(3.873+stop)/2,.134,.154,3.873-stop,3.103,base=True)
        solid(xx,(3.905+stop)/2,.148,3.905-stop,'fence')
        solid(xx,4.684,.151,1.625,'lowerPier')
        if far:
            for k in range(8):
                box('瓷砖',xx,Y0-(k+.5)*PITCH,3.093,.176,PITCH,RISE*(k+1)+.173)
            chain('铝',[(xx,y,DECK+.906+(3.925-y)*RISE/PITCH) for y in seql(3.94,-3.192,11)],.029,8)
            for y in seql(3.91,-3.19,10):
                col('铝',xx,y,DECK-.055+(3.925-y)*RISE/PITCH,.024,.982,7)
        else:
            box('灰泥',xx,-1.986,3.126,.164,5.923,2.175,grad=.853,base=True)
        xrail=xx-j*.109
        for k in range(0,steps,4):
            y=stair_start-(k+.33)*run
            col('门厅铝',xrail,y,z(k)-.074,.022,1.145,7)
        tube('门厅铝',(xrail,stair_start+.258,z(0)+.839),(xrail,edge+.068,BACK+.994),.034,N=9)
    # Sloped white cheek walls beside the entrances. The exit passage
    # across the last step remains open at the high end.
    for t in (-1,1):
        xp=x+t*1.503
        for i in range(8):
            y1=3.877-i*.877;y2=y1-.877
            h=3.532+i*.259
            box('石灰',xp,(y1+y2)/2,3.041,.163,.884,h-2.99)
            for u in (-.095,.095):
                v=xp+u
                face('瓷砖',[(v,y1,3.131),(v,y2,3.131),(v,y2,h+.259),(v,y1,h)])
            face('檐口',[(xp-.106,y1,h+.003),(xp+.106,y1,h+.003),
                        (xp+.106,y2,h+.262),(xp-.106,y2,h+.262)])
    for y in (4.336,5.303):
        col('支架',x,y,2.908,.187,.086,12)
        col('路灯',x,y,2.89,.133,.024,12)

def end_steps(s):
    for i in range(20):
        h=DECK*(i+1)/20
        x=(EDGE+(19.5-i)*.337)*s
        box('石灰',x,4.787,.022,.337,2.321,h-.021,grad=.796)
        box(RENDER,x,4.787,h-.028,.352,2.36,.028,.928,base=True)
        step(x,4.787,.345,2.36,h)
        box('檐口',x+.092*s,4.787,h,.03,2.236,.004,.939)
        if i%2==1:
            for y in (3.685,5.868):col('铝',x,y,h-.046,.026,1.003,7)
    for y in (3.685,5.868):
        for dz in (.456,.96):
            tube('铝',(s*EDGE,y,DECK+dz),(s*(EDGE+6.744),y,dz+.088),.031,N=8)
        hitline((s*EDGE,y),(s*(EDGE+6.744),y),.096,'fence')

def press_box():
    # Only the upper volume is enclosed. The warm central rows are open.
    z=DECK+6*RISE;y=-1.824;w=2*CENTER+.01
    box('瓷砖',0,-3.431,3.169,w,3.214,z+4.417-3.169,grad=.88)
    box(RENDER,0,y+.017,z,w,.059,.313)
    solid(0,-3.466,w+.01,3.292,'standhouse')
    box('基石',0,-1.256,3.173,w,1.151,z-3.173)
    step(0,-1.284,w,1.2,z)
    for u in (-4.697,0,4.697):
        base_window(u,y+.014,z+1.471,2.022,1.246,3,False)
        for s in (-1,1):
            box('阴缝',u+1.076*s,y+.05,z+1.324,.063,.141,1.481,.828)
    for h in (1.438,2.776):
        box('线脚',0,y+.056,z+h,w,.057,.019,.871)
    box('灰泥',0,y+.093,z+3.424,w,.219,.244,base=True)
    for s in (-1,1):
        box('窗框',s*.112,y+.138,z+3.242,.022,.026,.234)
    tube(GATE,(0,y+.14,z+3.328),(0,y+.31,z+3.329),.117,.154,18,caps=True)
    tube(RECESS,(0,y+.303,z+3.329),(0,y+.322,z+3.329),.119,N=16,caps=True)
    for s in (-1,1):
        with at(s*8.825,y,z):
            box('板岩',0,.041,0,.947,.113,2.433)
            box('空调机身',0,.092,.037,.877,.051,1.328,.851)
            for h in (.25,.986):box('窗框',0,.156,h,.703,.06,.032,.921)
            wall('门厅玻璃',-.404,.132,.404,.132,1.363,.964,.693)
            for h in (.081,1.364,2.064,2.327):box('铝',0,.161,h,.889,.054,.046)
            for x in (-.451,.451):box('铝',x,.169,.024,.058,.064,2.271)
            tube('门厅铝',(s*.296,.215,.851),(s*.296,.215,1.262),.023,N=6)
        col('窗框',s*9.297,y+.093,z+.121,.055,4.178,9)
        with at(s*(CENTER+.04),-3.337,z,-pi*.5*s):
            base_window(0,0,1.45,.738,1.399,1)
    box('檐口',0,-3.079,z+3.944,w+.78,4.463,.347,base=True)
    box(CAP,0,-.804,z+3.954,w+.884,.162,.536,base=True)
    for side in (-1,1):
        box(CAP,(w*.5+.361)*side,-3.016,z+3.961,.162,4.429,.522,base=True)
    box('防水层',0,-3.074,z+4.422,w+.684,4.313,.081)
    box(GUTTER,0,-.846,z+4.493,w+.958,.327,.083,base=True)
    for x in (-7.087,-2.546,2.546,7.087):
        box('暗框',x,-1.233,z+3.863,.579,.237,.112,base=True)
        box('路灯',x,-1.233,z+3.846,.491,.188,.023,base=True)

def stands():
    with group(label(24),SPORT,*P(289.56,534.62),-pi/2):
        exterior_base()
        tiers()
        for s in (-1,1):
            entrance(s)
            end_steps(s)
        press_box()
    portable_platform()



def office():
    # Single-storey annex beside the north stairs, visible at 24:16.
    # Only the shape of the sign can be resolved in the footage.
    w=9.87;d=7.958
    with group(label(27),SPORT,*P(287.84,362.76),-pi/2):
        foundation(0,0,w,d,3.619,foot=RENDER,cap=False)
        for side in (-1,1):
            base_window(2.637*side,d*.5,.982,1.434,1.583,2,True)
            with at(a=side*pi/2):
                col('铝',-2.873,w*.5+.069,.205,.056,3.439,9,.887)
                for z in [.51,2.334]:box(GATE,-2.873,w*.5+.058,z,.177,.162,.041)
        with at(a=pi):
            for x in [-3.35,-1.129,1.129,3.35]:
                base_window(x,d*.5,1.226,1.662,1.387,3,True)
        storage_door(0,d*.5,2.443,2.452)
        box('基石',0,d*.5+.352,.009,2.82,.728,.137)
        step(0,d*.5+.352,2.82,.728,.146)
        box('暗框',0,d*.5+.104,2.875,3.707,.221,.468,.93,base=True)
        box('丹漆',0,d*.5+.218,2.901,3.578,.029,.403,.811)
        for s in [-1,1]:box('窗框',0,d*.5+.281,3.107+s*.236,3.739,.326,.031,base=True)
        box('檐口',0,0,3.574,w+.33,d+.38,.173,base=True)
        box('锈钢',0,0,3.747,w+.249,d+.281,.097,.93)
        for x in seql(-4.87,4.87,22):
            box('锈钢',x,0,3.843,.061,d+.27,.047,.869)
        for s in (-1,1):
            box('檐口',s*(w*.5+.086),0,3.695,.129,d+.367,.217)
        for j in [-1,1]:box('窗框',0,j*(d*.5+.167),3.686,w+.291,.086,.182,.953)
        rect('铺地',0,d*.5+1.817,w+.213,3.667,.026,.983)



def portable_platform():
    # The silver wheeled platform on the south half of the apron can be
    # located against the finish stripe. Its purpose is not independently known.
    k='铝';rim='窗框'
    with group('24  西看台前 · 银色活动台架',SPORT,*P(289.56,534.62),-pi/2):
        with at(-41.496,0):
            n=10;rise=.291;run=.421
            front=11.294;rear=front-run*n
            for x in (-1.39,-.483,1.39):
                box('支架',x,(front+rear)/2,.144,.058,front-rear-.069,.059,base=True)
                tube(k,(x,front-.013,.127),(x,rear-.026,2.919),.038,N=7)
                for y in (front-.171,rear+.147):
                    tube('黑漆',(x-.043,y,.125),(x+.043,y,.125),.089,N=13,caps=True)
                    tube('支架',(x-.069,y,.125),(x+.066,y,.125),.031,N=9,caps=True)
                    for f in (-1,1):
                        box(k,x+f*.052,y,.119,.014,.089,.103)
                for j in (2,5,8,10):
                    y=front-(j-.087)*run
                    col(k,x,y,.137,.031,rise*j-.112,7)
                tube(k,(x,rear+.061,.21),(x,front-5*run,1.541),.022,N=6)
                tube(k,(x,front-5*run,.21),(x,rear+.061,2.939),.022,N=6)
            for y in (front-.124,rear+.069):
                box(k,0,y,.171,2.826,.061,.046,base=True)
            for s in (-1,1):
                tube('支架',(1.38*s,rear+.044,.18),(-1.38*s,rear+.044,2.877),.021,N=6)
                x=1.41*s
                for stepnum in (0,2,4,6,8,10):
                    y=front-stepnum*run;z=.204+stepnum*rise
                    col(k,x,y,max(.05,z-.164),.023,1.027,7)
                for dz in (.458,1.043):
                    tube(rim,(x,front,dz),(x,rear,dz+rise*n),.027,N=8)
                hitline((x,rear),(x,front),.084,'fence')
            for dz in (.47,.993):
                tube(rim,(-1.41,rear,3.011+dz),(1.41,rear,3.011+dz),.026,N=8)
            for x in (-.462,.39):
                col(k,x,rear,2.94,.023,1.046,7)
            hitline((-1.436,rear),(1.436,rear),.079,'fence')
            for j in range(n):
                z=.103+(j+1)*rise;y=front-(j+.5)*run
                box(k,.445,y,z-.105,1.863,.073,.059,base=True)
                for a in (-1,1):
                    box(rim,.445,y+.099*a,z-.053,1.875,.187,.053,.939,base=True)
                    for x in (-.391,1.284):
                        col('支架',x,y+.099*a,z,.013,.004,7)
                step(.445,y,1.876,.422,z)
            for j in range(2*n):
                z=.103+(j+1)*rise/2;y=front-(j+.5)*run/2
                box(k,-.947,y,z-.046,.936,.198,.046,base=True)
                for t in (-.056,.021,.072):box('支架',-.947,y+t,z,.84,.013,.006,.932)
                step(-.947,y,.952,.212,z)
            # First seat is slightly higher than a step. A small footrest
            # keeps its transition from the pavement below the walker's rise limit.
            box(k,.44,front+.087,.172,1.823,.185,.035,base=True)
            step(.44,front+.087,1.842,.193,.207)
            for p in (-.473,1.361):box(k,p,front+.069,.04,.052,.054,.146,base=True)
