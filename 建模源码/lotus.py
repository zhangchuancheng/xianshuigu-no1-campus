"""北院的浮叶和刚刚伸出水面的卷叶。花期按春天处理。"""
from finishes import *

mat('新荷 · 叶面','639362','grass_path_2.jpg',2.96,.544,norm=.193,kind='bloom')
mat('新荷 · 叶缘','8baa6b','grass_path_2.jpg',1.886,.648,kind='bloom')
mat('新荷 · 茎','586840','chalk.jpg',.62,.86)
mat('新荷 · 浅脉','a7b875',rough=.584)
mat('荷上水珠','cacfc6',rough=.099,metal=.33)
SEA=.197
def leaf(rnd,x,y,rad,h,a,slope,young):
    g=rnd.uniform
    phase=g(0,tau)
    twist=g(.011,.077)
    var=g(.76,1.093)
    z=SEA+h
    with at(x,y,z,a):
        def p(t,d):
            # The shallow funnel is asymmetrical, particularly where the new
            # leaves have not quite unrolled yet.
            l=rad*d
            u=l*cos(t);v=l*sin(t)
            wav=.047*sin(4.*t+phase)+.038*cos(7.*t+1.276*phase)+.021*sin(12.*t+twist)
            rise=l*d*(.184+wav*d+.026*cos(t)+twist)
            if young:
                rise+=d*d*rad*(.202+.686*sin(t)**2)
                v*=1.-.464*d
                u*=.913
            return (u,v*.932,rise+slope*v)
        def uv(u):return (.511+u[0]/(2.21*rad),.494+u[1]/(2.31*rad))
        n=27
        for j in range(n):
            a0=.018+j*(tau-.036)/n;a1=a0+(tau-.036)/n
            tone=var*(.97+.104*sin(1.57*j+phase))
            for lo,hi in [(0,.59),(.59,.923),(.923,1.)]:
                v=[p(a0,lo),p(a1,hi),p(a0,hi)] if not lo else [p(a0,lo),p(a1,lo),p(a1,hi),p(a0,hi)]
                face('新荷 · 叶缘' if hi==1. else '新荷 · 叶面',v,[uv(u) for u in v],tone)
            if j%2==0:
                u,v,w=p(a0,.03),p(a0,.59),p(a0,.963)
                o=(0.,0.,.0012)
                d=(.0017*sin(a0),-.0017*cos(a0),0)
                face('新荷 · 浅脉',[add(u,o),add(v,o),add(add(v,d),o),add(add(u,mul(d,2)),o)],t=tone*.847)
                face('新荷 · 浅脉',[add(v,o),add(w,o),add(add(v,d),o)],t=tone*.817)
        if h>.031:
            bend=rad*g(.39,.778)
            tube('新荷 · 茎',(bend,0,.114-z),(bend*.297,0,-.477*h),.01,.008,6)
            tube('新荷 · 茎',(bend*.297,0,-.477*h),(0.,0.,.004),.008,.006,6)
        if not young and g(0,1)<.189:
            d=g(.003,.009)
            oval('荷上水珠',0,0,d,d,d,d*.849,.961,6,4)

def bank(edge):
    # Keep the ground plane visible through the pond, and keep every leaf
    # within the shoreline even if the small bays are reshaped later.
    def inside(a,b):
        return sum(1 for u,v in zip(edge,edge[1:]+edge[:1])
                   if min(u[1],v[1])<=b<max(u[1],v[1])
                   and a<u[0]+(v[0]-u[0])*(b-u[1])/(v[1]-u[1]))%2
    groups=[(784.71,429.25,22,.79),(800.47,420.561,16,.65),
            (817.37,424.643,23,.73),(824.65,422.392,29,1.142),
            (847.78,420.953,23,.852),(851.62,442.53,9,.337),
            (829.2,452.77,31,1.),(841.81,449.23,27,.961),
            (831.29,435.84,10,.218),(839.01,429.89,8,.24)]
    rnd=random.Random(8706)
    g=rnd.uniform
    with assembly('N4'),group('北院 · 浮叶初生',GREEN):
        for i,(u,v,count,density) in enumerate(groups):
            taken=[]
            for j in range(count):
                az=j*2.395+i*.414
                span=sqrt(j)*g(.299,.425)
                x=X(u)+span*cos(az);y=Y(v)+span*sin(az)*.781
                if not inside(x,y):continue
                if any(hypot(x-xx,y-yy)<.178 for xx,yy in taken):continue
                if i in (8,9):
                    h=g(.011,.026);rad=g(.087,.167)
                else:
                    h=max(.014,density*g(-.471,.781))
                    rad=g(.142,.328)*(.816 if h<.09 else 1.)
                if not all(inside(x+a*rad,y+b*rad) for a,b in ((-1,0),(1,0),(0,1),(0,-1))):continue
                slope=g(-.573,.646)*min(1,h*3.7)
                leaf(rnd,x,y,rad,h,g(0,tau),slope,h>.28 and j%5==0)
                taken.append((x,y))
