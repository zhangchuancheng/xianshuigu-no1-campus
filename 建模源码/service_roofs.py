"""生活区与图书馆后场。影像可读屋顶边界，低处的门窗和支撑按估计补足。"""
from finishes import *
from layout import FEATURES
import random

RUST=mat('北院 · 红棕压型板','7e4e37','grey_plaster.jpg',2.438,.676,.157,norm=.376)
RIDGE=mat('北院 · 压型板脊','97735e','grey_plaster.jpg',2.381,.517,.319,norm=.234)
PAINT=mat('北院 · 棚顶米灰','cfc8b4','chalk.jpg',3.312,.657,.124,norm=.176)
PIPES=mat('北院 · 镀锌檩条','a7a298','chalk.jpg',2.172,.529,.472,norm=.187)
BACK=mat('北院 · 棚下钢架','52575a',rough=.531,metal=.338)
GREY=mat('北院 · 立柱座','968d7d','granite.jpg',2.19,.736,norm=.218)

def post(x,y,z):
    box(GREY,x,y,.012,.352,.348,.272,.858)
    box(PIPES,x,y,.286,.242,.232,.044)
    box(BACK,x,y,.321,.126,.126,z-.29)
    solid(x,y,.309,.304,'post')

def long_roof(code,x0,y0,x1,y1,depth,n,striped):
    # A shallow symmetric fold, aligned with the service boundary. Posts
    # sit clear of the walkway to the rear doors of both four-storey blocks.
    length=hypot(x1-x0,y1-y0)*S
    half=depth*S*.5
    z=2.739 if striped else 2.858
    ang=atan2(y1-y0,x1-x0)
    local=random.Random(9300+int(x0))
    with assembly(code),group(FEATURES[code][0],RES,*P(x0,y0),ang):
        for a in (-1,1):
            e=half*a
            joist=(half-.389)*a
            box(BACK,length/2,joist,z-.148,length+.028,.109,.15,base=True)
            box(PIPES,length/2,e,z-.116,length+.114,.177,.192,base=True)
            box(GREY,length/2,e,z+.042,length+.203,.218,.051)
            for i in range(n*4):
                x0=length*i/(4*n)
                x1=length*(i+1)/(4*n)
                shade=local.uniform(.945,.999)
                if striped and (i<n*4*.237 or i>n*4*.546):
                    shade*=local.uniform(.742,.897) if i%3 else .946
                pts=[(x0,0,z+.487),(x1,0,z+.487),(x1,e,z+.019),(x0,e,z+.019)]
                face(PAINT,pts if a==-1 else pts[::-1],t=shade)
                tube(PIPES,(x0,0,z+.5),(x0,e,z+.038),.026,N=6)
                if striped and (i<n*4*.237 or i>n*4*.546):
                    tube(GREY,(x0+.079,0,z+.509),(x0+.079,e,z+.052),.041,N=5)
            for j,x in enumerate(seql(.48,length-.48,n+1)):
                post(x,joist,z-.125)
                tube(BACK,(x,joist,z-.771),(x,joist-.712*a,z+.03),.058,N=7)
                if j<n:tube(BACK,(x,joist,z-.741),(x+.689,joist,z-.109),.046,N=6)
                if j:tube(BACK,(x,joist,z-.741),(x-.689,joist,z-.109),.046,N=6)
        for x in seql(.48,length-.48,n+1):
            box(BACK,x,0,z-.113,.118,half*2-.54,.131,base=True)
            for side in (-1,1):
                tube(BACK,(x,0,z+.414),(x,side*half,z-.024),.071,N=8)
                for s in range(1,5):
                    h=half*s*.19
                    tube(BACK,(x,side*half*(s-1)*.19,z+.399-(s-1)*.087),(x,side*h,z-.053),.031,N=6)
                    tube(BACK,(x,side*h,z-.049),(x,side*h,z+.397-s*.089),.026,N=6)
        box(PIPES,length/2,0,z+.463,length+.194,.16,.081)
        if striped:
            for u in (.02,length-.02):
                for a in (-1,1):
                    tube(PAINT,(u,0,z+.452),(u,a*half,z-.029),.119,N=8)

def west_cover():
    # The west roof is absent from the older numbered sketch. The taller
    # rust-coloured strip and its pale return can be adjusted as one unit.
    with assembly('W2'),group(FEATURES['W2'][0],RES,*P(220.71,187.55)):
        half=7.198;d=27.096
        rect('混凝土',0,0,14.981,d+.422,.022,.865)
        for s in (-1,1):
            e=half*s
            box(BACK,e,0,3.165,.129,d,.172,base=True)
            for y in seql(-d/2+.513,d/2-.516,8):
                post(e-.391*s,y,3.236)
                tube(BACK,(0,y,3.846),(e,y,3.288),.093,N=7)
                tube(BACK,(e-.391*s,y,2.412),(e-1.446*s,y,3.406),.058,N=6)
            for j in range(33):
                v0=d*(j/33-.5);v1=d*((j+1)/33-.5)
                pts=[(0,v0,3.926),(0,v1,3.926),(e,v1,3.368),(e,v0,3.368)]
                face(RUST,pts if s>0 else pts[::-1],t=.884+.104*cos(j*1.246))
                tube(RIDGE,(0,v0,3.944),(e,v0,3.381),.029,N=6)
            box(RIDGE,e,0,3.233,.153,d+.169,.184,base=True)
        box(RIDGE,0,0,3.896,.18,d+.117,.092)
        with at(10.972,-8.113):
            foundation(0,0,7.524,10.66,2.94,foot=GREY,cap=False)
            box(PAINT,0,0,2.923,7.844,10.97,.218,base=True)
            for i in range(10):box(PIPES,(i-4.5)*.763,0,3.147,.039,10.94,.059)
            for x in (-1.739,1.739):
                box(BACK,x,5.361,.027,2.733,.114,2.37)
                for j in range(17):box(PIPES,x,5.425,.126+j*.129,2.612,.042,.107,.819)

def small_room():
    # The map only identifies a facility in this area. Keep the little red
    # roof in the break between the longer covers independently movable.
    with group(label(29),RES,*P(*centers[28]),.064):
        w,d=5.114,7.738
        foundation(0,0,w,d,3.127,foot=GREY,cap=False)
        box('阴缝',0,0,3.112,w+.248,d+.23,.182,base=True)
        for s in (-1,1):
            edge=(w*.5+.251)*s
            pts=[(0,-d*.5-.33,3.714),(0,d*.5+.33,3.714),(edge,d*.5+.33,3.301),(edge,-d*.5-.33,3.301)]
            face(RUST,pts if s>0 else pts[::-1],t=1.148)
            box(RIDGE,edge,0,3.147,.119,d+.621,.179)
            for y in seql(-d/2-.31,d/2+.31,16):
                tube(RIDGE,(0,y,3.719),(edge,y,3.306),.021,N=6)
            y=s*(d*.5+.026)
            face('灰泥',[(-w*.5,y,3.232),(w*.5,y,3.232),(0,y,3.721)])
        box(RIDGE,0,0,3.697,.16,d+.801,.086)
        with at(0,d*.5):
            box(BACK,0,.028,.031,2.048,.093,2.488)
            for s in (-1,1):
                box(PIPES,s*.47,.089,.083,.921,.061,2.374,.765)
                box(BACK,s*1.714,.038,1.322,.776,.11,.758)
                for j in range(9):box(PIPES,s*1.714,.097,1.339+j*.084,.756,.076,.048,.782)
            box(GREY,0,.328,2.558,2.493,.801,.131,base=True)
            box(GREY,0,.266,.024,2.407,.614,.129)
            step(0,.266,2.407,.614,.153)

def build():
    west_cover()
    long_roof('N13',660.19,330.06,788.16,340.94,17.63,15,True)
    long_roof('N14',820.08,344.86,911.66,351.12,19.89,11,False)
    small_room()
