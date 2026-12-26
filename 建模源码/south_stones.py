"""南院石刻。照片未能辨认的浮雕局部采用简化的山水纹，不补写题款。"""
from finishes import *
from bronze import Wax
from layout import FEATURES
import numpy as np
import waterside

base=mat('南院石柱','dcc8b9','granite.jpg',1.925,.73,.02,.362)
floor=mat('石柱青台','a8a39a','granite.jpg',1.788,.79,.014,.324)
relief=mat('浮雕底板','534a42','granite.jpg',.616,.55,.357,.31)
lines=mat('浮雕阳纹','867768','granite.jpg',.593,.491,.467,.313)
rock=mat('太湖石','ead5ba','granite.jpg',.89,.861,.023,.652)
mats[rock]['smooth']=True
d=random.Random(4521)
r=d.uniform

def relief_panel(i):
    with group('石柱 · 浮雕'+str(i),GREEN,asset=True,detail='fitting'):
        # Fractured outlines with a raised edge. The three reliefs are an
        # interpretation of the contrasts in the small reference photos.
        edge=[(-.42,.073),(-.31,.016),(-.087,.057),(.165,0),(.384,.045),(.453,.211),
              (.452,1.274),(.385,1.508),(.277,1.675),(.012,1.791),(-.211,1.753),
              (-.285,1.657),(-.458,1.503),(-.426,1.113),(-.477,.651)]
        edge=[(x+r(-.021,.018),z+r(-.021,.023)) for x,z in edge]
        for (x,z),(u,v) in zip(edge,edge[1:]+edge[:1]):
            face(relief,[(0,.105,.89),(x,.094,z),(u,.094,v)],t=r(.876,1.018))
            face(relief,[(u,.094,v),(x,.094,z),(x,-.239,z),(u,-.239,v)])
            tube(lines,(x,.087,z),(u,.087,v),.014,N=5,t=.777)
        for j in range(4):
            pts=[]
            for m in range(19):
                x=-.36+.04*m
                z=.74-j*.122+(.607-.103*j)*abs(sin(2.93*x+i*.797+j*.71))**2
                pts.append((x,.12+j*.031,z+r(-.026,.023)))
            for a,b in zip(pts,pts[1:]):
                x,y,z=a;u,p,v=b
                face(lines if j%2 else relief,[(x,y,.231),(u,p,.231),b,a],
                     t=r(.714,.951))
                tube(lines,a,b,.016,.011,5,t=.913)
        for j in range(4):
            chain(lines,[(x,.229,.173+j*.043+.027*cos(7*x+i+j*.69))
                   for x in seql(-.296,.341,17)],.011,5,.803)
        x=(.174,-.187,.101)[i]
        oval(lines,x,.113,1.385,.114,.043,.114,.96,16,6)
        for side in [1,-1]:
            x=side*r(.218,.324)
            l=r(.485,.821);p=(x,.228,.36)
            q=(x+r(-.09,.089),.231,.36+l)
            tube(lines,p,q,.024,.011,6,.84)
            for j in range(7):
                u,v,h=mixv(p,q,.3+j*.109)
                f=(-1)**j
                tip=(u+.093*f,v,h+.066)
                tube(lines,(u,v,h),tip,.012,.005,4,.812)
                oval(lines,*tip,.054,.024,.037,.824,6,4)

def pillars():
    for i in range(3):relief_panel(i)
    with group('南院 · 石柱与浮雕',GREEN,*P(*FEATURES['S2'][1:3]),.14):
        for i in range(3):
            rad=8.04-.318*i;z=.109+i*.133
            col(floor,0,0,z,rad,.138,86,.901+i*.035)
            ring('石灰',0,0,rad-.034,.046,z+.14,n=86)
            # Concentric walking surfaces follow the circular edge.
            for j in range(-33,34):
                y=j*(rad/33.5)
                step(0,y,2*sqrt(rad*rad-y*y),rad/33.45,z+.137)
        ring('阴缝',0,0,6.89,.026,.518,n=69)
        for j in range(-5,6):
            z=j*1.34
            n=sqrt(7.385**2-z*z)
            line('阴缝',(-n,z),(n,z),.009,.519,.88)
            line('阴缝',(z,n),(z,-n),.009,.52,.851)
        # Ground positions constrained by five independent shadow feet,
        # two ground views and the southwest corner of the A building.
        for i,(x,y,h,a,s) in enumerate([(-.049,5.494,10.104,-.827,.992),
            (-4.539,-2.853,10.8,.336,.917),(.666,.59,12.99,-.14,.871),
            (.28,-6.027,9.397,.161,.942),(4.285,-2.964,8.697,-.38,.951)]):
            with at(x,y,0,a):
                radius=.717*s
                faces=4 if i in [0,1,4] else 8 if i==3 else 36
                reach=radius/cos(pi/faces)
                dz=h/round(h/.961)
                with at(a=pi/2-pi/faces):
                    for j in range(round(h/dz)):
                        hh=.514+j*dz
                        col(base,0,0,hh,reach,dz-.009,faces,r(.926,1.04),caps=False)
                        col('勒脚',0,0,hh+dz-.012,reach*.998,.015,faces,.96,caps=False)
                    disk(base,0,0,reach,.518+h,.965,faces,a=0,b=tau)
                solid(0,0,radius*2,radius*2,'post')
                low=(1.952,2.116,2.403,1.916,1.869)[i]
                tall=(1.329,1.097,1.733,1.031,1.127)[i]
                high=h-(2.586,2.807,3.64,3.309,3.432)[i]
                if i==2:
                    panels=[(-.156,low,tall),(-1.07,high,1.02),(pi-.11,low,1.28),(pi-.822,high,.91)]
                elif i in (0,4):
                    panels=[(0,low,tall),(-pi/2,high,1.106),(pi,low,.968),(pi/2,high,1.154)]
                elif i==1:
                    panels=[(0,low,tall),(-pi/2,high,1.031),(pi,low,.942),(pi/2,high,.914)]
                else:panels=[(0,low,tall),(-pi/2,high,.932),(pi,low,1.013)]
                for j,(angle,z,stretch) in enumerate(panels):
                    with at(a=angle):
                        place('石柱 · 浮雕'+str((2*i+j)%3),0,radius-.024,z,
                              scale=(.901 if i==2 else 1.057,1.,stretch))
        for side in [-1,1]:
            for x in [-5.18,5.18]:
                col('地灯',x,side*2.91,.506,.138,.036,11)
                col('铝',x,side*2.91,.541,.124,.022,11)
                disk('路灯',x,side*2.91,.103,.566,.74,14)
        for a in [.161,.773,1.114,2.151,2.468,3.59,4.121,5.394,5.733]:
            for j in range(7):
                ang=a+.045*j;rad=8.872+r(-.22,.26)
                x=rad*cos(ang);y=rad*sin(ang)
                if -2.81<x<3.13 or (y>0 and x<-.1 and y<2.96):continue
                place('花灌木'+str((j+int(ang))%3),x,y,.088,ang,(1.03,1.,r(.48,.876)),(.873,.863,.815))

def pierced():
    # Distinct triangular Taihu stone. Two natural holes are open in the actual
    # mesh. A plane ground across the near lobe carries the one legible glyph.
    with group('刻石 · 悟',GREEN,*P(703.47,641.92),1.357):
        wax=Wax(.053,(-2.5,-1.433,-.881),(2.666,1.339,4.483))
        wax.blob((.078,0,.466),1.801,.622,.657,.146)
        wax.stroke((-.996,.025,.522),(-.74,-.064,2.72),.622,.541,.188)
        wax.stroke((-.74,-.064,2.726),(-.525,-.08,3.391),.548,.283,.07)
        wax.stroke((-.634,-.02,2.828),(1.248,.033,.707),.617,.618,.181)
        wax.blob((-.839,.088,1.741),.604,.631,.762,.151)
        wax.blob((-.363,-.03,2.6),.614,.474,.624,.233)
        wax.blob((1.549,0,.771),.498,.464,.413,.176)
        wax.blob((-.405,-.037,3.186),.41,.37,.436,.079)
        wax.blob((-.143,-.046,2.771),.379,.389,.429,.19)
        wax.stroke((-.087,.79,1.121),(.067,-.81,1.124),.314,.372,.046,True)
        wax.stroke((-.247,.68,2.973),(-.134,-.671,3.157),.129,.173,.048,True)
        wax.stroke((-.002,.635,1.513),(-.131,-.637,1.484),.124,.168,.054,True)
        wax.stroke((-.271,.018,1.927),(-.184,.018,3.008),.16,.179,.076,True)
        wax.stroke((-.916,.691,2.856),(-.948,-.681,2.798),.243,.205,.069,True)
        wax.stroke((-.073,.971,1.192),(-.137,-.87,1.11),.336,.296,.051,True)
        wax.stroke((.928,.877,.131),(.859,-.566,.087),.219,.313,.051,True)
        for i in range(33):
            x=r(-1.713,1.85)
            z=r(.09,3.12)
            if abs(x+.882)<.56 and 1.015<z<2.364:continue
            wax.blob((x,r(-.39,.719),z),r(.075,.25),r(.091,.21),r(.07,.364),.034,cut=True)
        x,y,z=wax.grid
        wx=np.sin(x*15.07+y*6.79+z*11.21)*np.sin(z*8.87-y*7.44+x*4.62)
        wy=np.cos(x*31.3-y*23.72)*np.sin(z*22.71-y*40.1)
        wax.f+=.097*wx+.038*wy+.073*np.cos(x*8.47+y*9.1+z*5.4)+.079*np.sin(4.4*x-4.96*z)
        wax.f=np.minimum(wax.f,np.maximum(np.maximum(abs(x+.852)-.343,abs(z-1.732)-.344),abs(y-.368)-.128))
        wax.f=np.maximum(wax.f,y-.462)
        wax.surface(rock)
        sign('悟',.713,.721,-.852,.462,1.363,'green','kai',.006)
        solid(.01,0,3.439,1.116,'rock')
        for i in range(19):
            a=tau*i/19
            place('花灌木'+str(i%2),1.987*cos(a),.989*sin(a),.097,a,
                  (r(.71,1.079),r(.838,1.06),r(.399,.733)),(.936,.991,.654))
        for i in range(7):
            place('水岸 · 莎草0',r(-1.907,1.882),r(.666,1.224),.119,r(0,tau),r(.673,1.49))

def other_stones():
    hold=waterside.dice.getstate()
    waterside.dice.seed(7896)
    with group('刻石 · 劝善',GREEN,*P(745.8,504.28),pi):
        box('基石',0,.052,.081,3.29,.826,1.31)
        for s in [-1,1]:
            waterside.rock(s*1.698,0,.084,.516,.48,1.26,.27*s,'基石',.963)
        for t in seql(-1.88,1.89,7):
            waterside.rock(t,-.059,1.114,.51,.437,r(.356,.589),r(0,1),'基石',.934)
            place('花灌木0',t,0,1.299,t,(.931,.759,.661))
            for j in range(4):
                place('水岸 · 莎草1',t+r(-.187,.178),r(.538,.833),.094,r(0,tau),r(.78,1.219))
        for i,string in enumerate(['勿以善小而不为','勿以恶小而为之']):
            sign(string,2.77,.364,0,.466,.851-i*.452,'redstone','calli',.005)
        solid(0,0,3.93,.888,'rock')
    with group('刻石 · 弘毅',GREEN,*P(871.71,647.64),.822):
        box('基石',0,0,.105,3.274,1.779,.34)
        waterside.rock(-.851,0,.406,1.182,.883,1.678,-.19,'岩石',1.19,12)
        waterside.rock(1.,-.1,.454,1.,.806,1.264,.161,'岩石',1.06,11)
        wax=Wax(.053,(-1.96,-1.314,-.142),(2.213,1.267,3.84))
        wax.stroke((-.319,.051,.788),(.234,.16,2.578),.768,.693,.202)
        wax.blob((.544,0,1.696),.796,.742,.871,.344,tilt=.217)
        wax.blob((.21,.273,2.011),.523,.714,.842,.233)
        wax.blob((.803,.061,2.332),.66,.449,.438,.177)
        x,y,z=wax.grid
        wax.f+=.051*np.sin(x*10.13+y*7-z*10.23)+.045*np.sin(x*29.1-y*32.7+z*16.31)*np.cos(y*4.7-x*19.3-z*8.8)
        wax.f=np.maximum(wax.f,y-.656)
        wax.surface('岩石')
        for i,c in enumerate('弘毅'):sign(c,.462,.482,.181,.656,2.085-.571*i,'redstone','kai',.009)
        solid(.05,0,3.48,1.72,'rock')
    waterside.dice.setstate(hold)
