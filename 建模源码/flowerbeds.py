"""The spherical flower displays from the early photos, kept in the plaza beds."""
from finishes import *
oleander=mat('花架 · 朱红','c13d37','chalk.jpg',.40,.82)
yellow=mat('花架 · 金叶','b8ba41','veins.jpg',.41,.79)
copper=mat('花架 · 红叶','823737','veins.jpg',.38,.8)
deep=mat('花架 · 绿叶','306038','veins.jpg',.38,.846)
ivory=mat('花架 · 银白','fff8d7','chalk.jpg',.7,.8)
shade=mat('花架 · 细梗','485323')
petal=mat('花架 · 花心','edaf4a')
r=random.Random(62196)
U=r.uniform
def bud(k,center,radius,out,n=5):
    # A compact saucer of folded petals. The local z axis points out of the bed.
    axis=unit(cross(out,(0,0,1)) if abs(out[2])<.91 else cross(out,(0,1,0)))
    mate=unit(cross(out,axis));ang=U(0,tau)
    def xyz(t,d=1,z=.3):
        return add(center,mul(add(add(mul(axis,d*cos(t+ang)),mul(mate,d*sin(t+ang))),mul(out,z)),radius))
    for i in range(n):
        t=i*tau/n
        face(k,[center,xyz(t-.594,.854,.409),xyz(t,U(.88,1.18),.704),xyz(t+.594,.854,.48)],t=U(.794,1.))
    face(petal,[xyz(0,.244,.181),xyz(2.121,.251,.183),xyz(4.122,.25,.192)])
def border(name,k):
    with group(name,BUSH,asset=True,detail='bush'):
        for j in range(3):
            x=-.336+j*.341
            oval(k,x,U(-.021,.021),.177,.26,.236,U(.173,.228),U(.481,.651),11,6)
        for j in range(167):
            x=U(-.52,.52);a=U(-pi*.561,pi*.561)
            base=(x,.171*sin(a),.17+.16*cos(a))
            v=(U(-.097,.097),.064*sin(a)+U(-.022,.022),.063*cos(a)+U(.024,.086))
            o=U(-.84,.84)
            u=(.034*cos(o),-.034*sin(o),.009*sin(o))
            mid=add(base,mul(v,.479))
            face(k,[base,add(mid,u),add(base,v),sub(mid,u)],t=U(.68,1.))
def globe(name,red):
    with group(name,BUSH,asset=True,detail='streetmetal'):
        h=2.219 if red else .664
        ra=.623 if red else .881
        base=(0,0,h)
        if red:
            col('绿漆',0,0,.031,.057,2.07,10)
            for j in range(11):
                t=j*2.4
                oval(deep,.134*cos(t),.134*sin(t),.288+.088*j,.174,.198,.338,1.,9,6)
            for i in (-1,1):
                oval(deep,.389*i,0,1.071,.212,.112,.49,.807,11,7)
                tube(shade,(.032*i,0,.42),(.407*i,0,1.462),.035,N=6)
        oval('篱',0,0,h,ra*.923,ra*.933,ra*.899,.916,18,12)
        for j in range(490 if red else 408):
            a=tau*U(0,1)
            z=U(-1 if red else -.55,1);v=sqrt(1-z*z)
            d=(v*cos(a),v*sin(a),z)
            p=add(base,mul(d,ra*U(.89,.997)))
            u=(.059*sin(a),-.059*cos(a),.015)
            face(deep,[add(p,u),sub(p,u),add(p,mul(d,.113))],t=U(.731,.981))
            if red and r.random()<.643:
                bud(oleander if r.random()<.94 else ivory,add(p,mul(d,.057)),U(.047,.083),d)
        if not red:
            for j in range(19):
                a=tau*j/19
                pts=[]
                for k in range(16):
                    t=1.893*k/15+.219
                    d=(sin(t)*cos(a),sin(t)*sin(a),cos(t))
                    p=add(base,mul(d,ra*1.004))
                    pts.append(p)
                    bud(ivory,p,U(.036,.068),d)
                chain(shade,pts,.009,4)
def build():
    # The present shape of the paving is preserved. Each display stays
    # inside the footprint of an existing planted island.
    red,white='东广场 · 红花球','东广场 · 银白花球'
    edge,under='东广场 · 金叶女贞','东广场 · 红叶矮篱'
    globe(red,True);globe(white,False);border(edge,yellow);border(under,copper)
    with assembly('E3'):
        for y,d in ((543.56,-1),(604.03,1)):
            x=967.91
            for k,u,v,t,s in [(red,x+.874,y,.29*d,1.083),(white,x-.479,y+4.19*d,2.031*d,.972)]:
                place(k,*P(u,v,.101),t,s)
                solid(X(u),Y(v),1.62*s,1.66*s,'hedge')
            for j in range(4):
                u=x-3.26+j*2.1
                for tag,dv in ((edge,-1.743),(under,-2.759)):
                    place(tag,*P(u,y+dv*d,.111),0,(.993,1.071,1.19 if tag==edge else .726))
            for j in range(10):
                for tag,u in ((edge,963.61),(under,972.16)):
                    place(tag,*P(u,y+d*(j*2.087+.176),.092),pi/2,(1.06,1.092,1.128 if tag==edge else .856))
