"""操场小路的地面与排水。按相册南望视角调整分缝和石墩边的井盖。"""
from finishes import *
mat('槐荫路','f1f1ef','courtwalk.jpg',10.1,.855,norm=.466)
mat('旧铁','40433e','granite.jpg',.627,.614,.31)
mat('栅面','5f625b','granite.jpg',.467,.56,.46)
mat('锈斑','684936','granite.jpg',.657,.876,.231)
mat('井心','827f6c','grey_plaster.jpg',.917,.82,.158)
mat('深缝','574c40')
mat('碎棕叶','986230',rough=.807)
mat('浅棕叶','b18c53',rough=.807)
mat('槐花落瓣','f4eaca',rough=.764)
def material():
    import numpy as np
    from surfaces import normal,store,mortar
    # One continuous UV unwrap runs between the two crosswalks. Independent
    # slabs, stains and old seam repairs remove the repeated pattern.
    rng=np.random.default_rng(66217)
    w,h=768,6144
    u=np.arange(w,dtype=np.float32)[None,:]/w
    v=np.arange(h,dtype=np.float32)[:,None]/h
    def field(n,nv=None):
        m=n*8 if nv is None else nv
        p=rng.normal(0,1,(m+1,n+1)).astype(np.float32)
        x=u*n;y=v*m
        i=x.astype(np.int32);j=y.astype(np.int32)
        x=x-i.astype(np.float32);y=y-j.astype(np.float32)
        x=x*x*(3-2*x);y=y*y*(3-2*y)
        a=p[j,i]*(1-x)+p[j,i+1]*x;b=p[j+1,i]*(1-x)+p[j+1,i+1]*x
        return a+(b-a)*y
    fine=rng.normal(0,1,(h,w)).astype(np.float32)
    aggregate=field(276)
    spots=field(51)*.61+field(168)*.343
    broad=field(4)+field(8)*.47+field(15)*.31+field(32)*.18
    ox=(u*(650.8-629.2)+629.2-638.14)*.478
    oy=(v*(661.2-493.21)+493.21-497.89)*.478
    noise=aggregate*.0021+spots*.0037
    ds=np.minimum(np.abs(ox+noise),mortar((oy+noise+.0024*field(7,81))/3.968)*3.968)
    joint=np.clip(1.-ds*56.,0.,1.)
    dust=np.exp(-ds*17.)
    grey_stain=np.clip((broad*.49+field(9,68)+spots*.339-1.179)*1.266,0.,1.)
    dark=np.exp(-np.minimum(u,1-u)*17.)*(23.+broad*4.7)
    brushed=field(43,2586)
    pores=np.maximum(0.,-fine-1.53)*27.+np.maximum(0.,-aggregate-1.8)*38.
    seeds=rng.uniform(-4.1,4.1,(23,2)).astype(np.float32)
    tone=seeds[np.floor(oy/3.968+1).astype(int),(ox>0).astype(int)]
    light=(tone+fine*8.98+aggregate*6.8+broad*5.51+spots*4.3-pores+brushed*3.65
           -joint*91.-dust*17.-grey_stain*21.-dark)
    store('courtwalk.jpg',np.stack((189.2+light,184.+light,173.+light*1.01),axis=2),90)
    normal('courtwalk',aggregate*.31+fine*.215+brushed*.081-joint*2.29-pores*.0138,1.14)

def assets():
    with group('沿道 · 井盖',PATH,asset=True,detail='streetmetal'):
        base=.032
        disk('阴缝',0,0,.439,base,n=45)
        ring('路边',0,0,.422,.074,base+.003,n=52)
        disk('旧铁',0,0,.364,base+.005,n=40)
        for i,(k,r,w) in enumerate([('锈斑',.356,.021),('栅面',.334,.018),('栅面',.305,.007),
                            ('栅面',.208,.005),('旧铁',.111,.007),('栅面',.068,.006)]):
            ring(k,0,0,r,w,base+.008+i*.00027,n=43)
        disk('井心',0,0,.059,base+.012,n=20)
        for i in range(24):
            with at(a=i*tau/24):
                line('栅面',(.104,0),(.3,.038),.006,base+.013)
                for d in [.138,.221,.266]:
                    rect('栅面',d,-.024,.024,.008,base+.014)
                if i%6==0:
                    rect('黑漆',.273,0,.024,.047,base+.016)
    with group('沿道 · 雨水箅子',PATH,asset=True,detail='streetmetal'):
        rect('阴缝',0,0,.456,.692,.032)
        rect('旧铁',0,0,.397,.64,.035)
        for s in [-1,1]:
            box('栅面',s*.2,0,.035,.024,.664,.009)
            for i in range(11):
                y=(i-5)*.055
                rect('黑漆',s*.094,y,.159,.027,.037)
                line('栅面',(s*.014,y-.014),(s*.18,y-.014),.005,.039)
            box('栅面',0,s*.305,.035,.399,.044,.01)
        box('栅面',0,0,.035,.026,.64,.01)
    rr=random.Random(12443)
    R=rr.uniform
    for j in range(4):
        with group('槐花 · 路边散落'+str(j),BUSH,asset=True,detail='petals',shadow=False):
            for m in range(134):
                k=rr.choice(['碎棕叶','浅棕叶']) if m%5==1 else '槐花落瓣'
                d=R(.013,.034) if m%5==1 else R(.005,.012)
                with at(R(-.501,.487),R(-.913,.898),R(.0001,.0021),R(-pi,pi)):
                    for s in [-1,1]:
                        pts=[(-d,0,0),(-d*.317,d*.406*s,d*.149),(.466*d,d*.431*s,d*.119),(d,.07*d,d*.17)]
                        face(k,pts,t=R(.792,1.))
def install():
    quad('槐荫路',X(629.2),Y(493.21),X(650.8),Y(661.2),.027,uv=uvrect())
    # The first drain and narrow fissure next to the three stone bollards.
    for side in [-1,1]:
        place('沿道 · 雨水箅子',*P(640+side*6.28,497.89))
        for y in range(510,655,20):place('沿道 · 雨水箅子',*P(640+side*9.37,y))
    rr=random.Random(447)
    r=rr.uniform
    for j in range(29):
        p=(X(645.71),Y(497.89)) if j==0 else (X(r(631,649)),Y(r(498,656)))
        a=-1.71 if j==0 else r(-pi,pi)
        path=[p]
        for k in range(rr.randint(5,18) if j else 21):
            turn=a+r(-.619,.641)
            d=r(.045,.166)
            p=add((*p,0),(cos(turn)*d,sin(turn)*d,0))[:2]
            line('深缝',path[-1],p,r(.004,.015),.032,r(.741,1))
            if rr.random()<.23:
                l=turn+1.12
                q=(p[0]+.135*cos(l),p[1]+.135*sin(l))
                line('阴缝',p,q,.007,.034)
            path.append(p)
    for j in range(37):
        x=r(629.77,632.66) if j%5 else r(637.75,649.668)
        y=r(497,657)
        place('槐花 · 路边散落'+str(j%4),*P(x,y,.029),r(-.643,.642),(r(.86,1.74),r(.69,1.42),1.))
