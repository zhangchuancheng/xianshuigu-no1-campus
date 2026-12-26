"""南院坐像。按实景中的坐姿、前倾、托腮手势与压低的帽檐重塑轮廓。
体积笔触只生成最终铜像的表面，Blender 和离线漫游使用同一张网格。
"""
import numpy as np
from finishes import *
import waterside
from layout import FEATURES

mat('坐像铜绿','686b61','granite.jpg',.563,.539,.434,.521)
mats['坐像铜绿']['smooth']=True
mat('铜像岩座','858c83','granite.jpg',.49,.57,.431,.587)
mat('粉红花岗岩','e1cbb5','granite.jpg',1.014,.52,.04,.25)
mat('红褐花岗岩','884d3c','granite.jpg',1.008,.485,.085,.234)

class Wax:
    def __init__(self,spacing=.0172,start=(-.81,-.768,-.128),end=(.85,1.286,2.824)):
        self.s=spacing
        self.origin=np.array(start)
        p=np.array(end)
        dims=np.ceil((p-self.origin)/spacing).astype(int)
        self.f=np.full(dims,.276,np.float32)
        self.grid=[(self.origin[a]+np.arange(n,dtype=np.float32)*spacing).reshape(
            tuple(n if i==a else 1 for i in range(3))).astype(np.float32) for a,n in enumerate(dims)]
    def bbox(self,a,b,pad):
        return tuple(slice(max(0,int((min(x,y)-m-o)/self.s)-1),
                          int((max(x,y)+m-o)/self.s)+2) for x,y,m,o in zip(a,b,pad,self.origin))
    def coords(self,slice3,p):
        return tuple(g[tuple(s if i==j else slice(None) for i,s in enumerate(slice3))]-v
                     for j,(g,v) in enumerate(zip(self.grid,p)))
    def merge(self,b,v,k,cut):
        u=self.f[b]
        if cut:u=-u
        q=np.maximum(0,k-np.abs(u-v))
        f=np.minimum(u,v)-q*q*(.25/k)
        self.f[b]=-f if cut else f
    def blob(self,p,a,b,c,blend=.04,tilt=0.,roll=0.,cut=False):
        margin=blend*max(a,b,c)/min(a,b,c)
        z=self.bbox(p,p,[max(a,b,c)+margin]*3)
        x,y,h=self.coords(z,p)
        if tilt:y,h=y*cos(tilt)-h*sin(tilt),h*cos(tilt)+y*sin(tilt)
        if roll:x,h=x*cos(roll)-h*sin(roll),h*cos(roll)+x*sin(roll)
        v=(np.sqrt((x/a)**2+(y/b)**2+(h/c)**2)-1)*min(a,b,c)
        self.merge(z,v,blend,cut)
    def stroke(self,p,q,r0,r1,blend=.044,cut=False):
        z=self.bbox(p,q,[max(r0,r1)+blend]*3)
        d=self.coords(z,p)
        span=sub(q,p)
        t=np.clip(sum(x*y for x,y in zip(d,span))/sum(x*x for x in span),0,1)
        v=np.sqrt(sum((x-t*y)**2 for x,y in zip(d,span)))-r0-(r1-r0)*t
        self.merge(z,v,blend,cut)
    def surface(self,k):
        # One vertex per boundary cell, averaging real edge intersections.
        # Order the four incident cells around each edge in scene coordinates.
        f=self.f
        weights=[]
        links=[]
        for a in range(3):
            lo=[slice(None)]*3;hi=lo.copy()
            lo[a]=slice(None,-1);hi[a]=slice(1,None)
            p,q=f[tuple(lo)],f[tuple(hi)]
            cross=(p<0)!=(q<0)
            indices=np.argwhere(cross)
            ijk=tuple(indices.T)
            w=p[ijk]/(p[ijk]-q[ijk])
            verts=indices.astype(float)
            verts[:,a]+=w
            u,v=(a+1)%3,(a+2)%3
            cell=np.zeros((4,3),dtype=np.int32)
            cell[[0,3],u]=-1;cell[[0,1],v]=-1
            ids=indices[:,None,:]+cell
            outward=p[ijk]<0
            ids[outward]=ids[outward,::-1,:]
            weights.append(verts)
            links.append(np.ravel_multi_index(tuple(ids.transpose(2,0,1)),f.shape))
        ids,inv=np.unique(np.concatenate(links),return_inverse=True)
        inv=inv.reshape((-1,4))
        points=np.zeros((len(ids),3))
        wt=np.bincount(inv.ravel(),minlength=len(ids))
        np.add.at(points,inv.reshape(-1),np.repeat(np.concatenate(weights),4,axis=0))
        points=points/wt[:,None]*self.s+self.origin
        for a in [.406,.375,.214]:
            lap=np.zeros_like(points)
            np.add.at(lap,inv.ravel(),points[np.roll(inv,1,axis=1).ravel()])
            avg=lap/wt[:,None]
            bend=points-avg
            points-=a*bend
        # A patchy cold patina and slightly brighter worn ridges.
        x,y,z=points.T
        grain=np.sin(x*23+y*43+z*14)*np.cos(x*81+y*9-z*42)+np.sin(x*14-y*13+z*7)
        points+=.122*grain[:,None]*bend
        shade=np.clip(.873+.045*grain+np.linalg.norm(bend,axis=1)*12,.61,.998)
        tone=np.stack((shade*.926+.026*np.sin(z*6),shade*.997,shade*.944),axis=1)
        pos=points.tolist();tone=tone.tolist()
        uv=np.stack((1.78*x+1.396*y,1.71*z+.263*x),axis=1).tolist()
        for a,b,c,d in inv.tolist():
            face(k,[pos[a],pos[b],pos[c],pos[d]],[uv[a],uv[b],uv[c],uv[d]],
                 cols=[tone[a],tone[b],tone[c],tone[d]])

def seated():
    wax=Wax()
    ball=wax.blob;line=wax.stroke
    # Bent legs. The left knee is a little higher than the right.
    for s in (-1,1):
        hip=(s*.181,-.19,1.046)
        knee=(s*.234+.024,.462-.035*s,1.13+.062*s)
        ankle=(s*.162,.176-.036*s,.273)
        foot=(s*.174,.309-.031*s,.163)
        ball(hip,.241,.281,.244,.078)
        line(hip,knee,.221,.164,.068)
        ball((s*.209,.094,1.117),.211,.348,.179,.056,tilt=.023-s*.065)
        ball(knee,.153,.163,.159,.051)
        line(knee,ankle,.135,.071,.043)
        line((s*.227,.306,.894),(s*.198,.171,.552),.143,.104,.067)
        line((s*.206,.474,.967),(s*.161,.246,.334),.057,.041,.034)
        ball(ankle,.101,.091,.105)
        line((s*.157,ankle[1]-.047,.163),(s*.213,foot[1]+.096,.139),.092,.087,.035)
        ball(foot,.121,.223,.093,.044,tilt=.17)
        for j in range(5):
            ball((s*(.123+.039*j),foot[1]+.216-.014*j,.125),.029,.061-.004*j,.037,.008)
    # Shoulders twist towards the elbow which bears most of the weight.
    ball((0,-.151,1.241),.368,.281,.298,.089,tilt=.48)
    line((0,-.124,1.256),(-.052,.171,1.798),.262,.299,.083)
    ball((-.026,.067,1.587),.361,.263,.449,.083,tilt=.632)
    ball((-.041,.234,1.779),.412,.298,.297,.079,tilt=.748,roll=-.08)
    for s in (-1,1):
        line((s*.163,-.246,1.424),(s*.224,.143,1.96),.096,.146,.055)
        line((s*.309,.222,1.896),(0,.303,2.073),.15,.119,.072)
        # Low seams at the shoulders of the draped bronze.
        line((s*.278,-.048,1.68),(s*.346,.275,1.851),.074,.117,.031)
    line((-.024,.256,1.986),(.014,.484,2.123),.181,.141,.074)
    # Supporting right arm, hand curled against the underside of the jaw.
    shoulder=(-.378,.331,1.846);elbow=(-.104,.607,1.321);wrist=(.072,.792,1.833)
    ball(shoulder,.171,.189,.178,.044)
    line(shoulder,elbow,.139,.092,.041)
    line((-.326,.424,1.747),(-.186,.527,1.459),.136,.124,.044)
    ball(elbow,.117,.122,.102,.033)
    line(elbow,wrist,.118,.074,.029)
    line((-.071,.654,1.414),(.048,.757,1.714),.124,.096,.046)
    ball((.047,.782,1.914),.115,.087,.128,.018,tilt=-.24)
    for i in range(4):
        x=-.034+i*.052
        z=1.982+.022*sin(i*1.49)
        line((x,.801,1.912),(x-.004,.839,z),.031,.032,.009)
        line((x-.004,.839,z),(x+.019,.749,z+.032),.031,.024,.007)
    line((.114,.774,1.897),(.128,.722,1.984),.046,.028,.011)
    # The other forearm crosses the knees and the fingers hang down freely.
    a=(.374,.176,1.916);b=(.459,.455,1.411);c=(.112,.661,1.247)
    ball(a,.172,.19,.196,.048)
    line(a,b,.142,.095,.042)
    line((.399,.269,1.794),(.442,.36,1.579),.137,.124,.054)
    line(b,c,.115,.076,.032)
    ball(b,.114,.115,.115,.024)
    ball((.079,.677,1.18),.122,.065,.115,.017,tilt=-.25,roll=.81)
    for i in range(4):
        x=-.014+i*.048
        end=(x-.062,.692,1.054+i*.009)
        line((x,.699,1.175+i*.006),end,.026,.026,.009)
        line(end,(x-.082,.657,1.002+.019*i),.026,.018,.009)
    line((.167,.636,1.235),(.187,.69,1.108),.043,.028,.024)
    # Lowered head and deep brow below a rolled cap. Shadows beneath the
    # brows and the lip remain visible from the walkway.
    ball((.027,.576,2.233),.202,.22,.244,.041,tilt=.28)
    ball((.029,.682,2.152),.17,.164,.172,.029,tilt=-.21)
    ball((.029,.713,2.049),.106,.098,.071,.016)
    for s in (-1,1):
        ball((.023+s*.181,.606,2.191),.04,.059,.079,.019,tilt=.14)
        ball((.024+s*.085,.782,2.177),.079,.053,.064,.021)
        ball((.029+s*.083,.819,2.231),.057,.064,.032,.009,cut=True)
        line((.029+s*.011,.808,2.267),(.029+s*.135,.758,2.28),.041,.034,.009)
    line((.029,.803,2.27),(.031,.872,2.167),.032,.041,.012)
    line((-.034,.813,2.105),(.091,.813,2.103),.019,.018,.013)
    line((-.025,.829,2.098),(.077,.83,2.097),.012,.009,.007,True)
    ball((.026,.549,2.364),.216,.244,.196,.026,tilt=.22)
    ball((.023,.753,2.342),.219,.204,.033,.012,tilt=.19)
    line((-.154,.659,2.351),(.028,.8,2.378),.038,.026,.014)
    line((.028,.8,2.378),(.209,.669,2.336),.027,.027,.013)
    wax.surface('坐像铜绿')


def monument():
    with assembly('S1'),group('思想者 · 红石基座与铭文',GREEN,*P(*FEATURES['S1'][1:3]),pi):
        k='粉红花岗岩'
        col('红褐花岗岩',0,0,.191,1.566,.248,54)
        col('红褐花岗岩',0,0,.438,1.567,.034,54,r2=1.529)
        for j in range(30):
            with at(a=tau*j/30):
                box('基石',0,1.566,.195,.012,.006,.243,.568)
                box('基石',0,1.398,.47,.009,.251,.004,.69)
        box(k,0,0,.471,2.131,1.961,.145)
        box(k,0,0,.616,1.891,1.774,.091,.92)
        box(k,0,0,.702,1.723,1.627,.843)
        box(k,0,0,1.538,1.886,1.827,.089,.917,base=True)
        box(k,0,0,1.626,1.983,1.914,.073,.94,base=True)
        box(k,0,0,1.698,2.131,2.044,.137,base=True)
        sign('思想者',1.256,.282,0,.813,1.149,'gold','kai',.006)
        sign('Thinker',.951,.201,0,.813,.861,'gold','roman',.011)
        solid(0,0,2.18,2.09)
        for a in seql(0,tau,17)[:-1]:
            with at(a=a):step(0,1.246,.589,.636,.474)
    with assembly('S1'),group('思想者 · 铜像',GREEN,*P(*FEATURES['S1'][1:3],1.836),pi):
        # Faceted seat, kept separate from the flowing metal figure.
        hold=waterside.dice.getstate()
        waterside.dice.seed(8387)
        with at(0,-.165):
            waterside.rock(.007,.04,.023,.553,.666,.138,.048,'铜像岩座',1.,16)
            waterside.rock(-.027,-.22,.116,.421,.344,.752,-.085,'铜像岩座',.901,14)
            waterside.rock(-.239,-.137,.107,.206,.343,.517,-.336,'铜像岩座',.87,10)
            waterside.rock(.229,-.217,.088,.211,.392,.66,.174,'铜像岩座',.96,12)
            waterside.rock(.086,-.412,.241,.328,.259,.527,-.23,'铜像岩座',.938,9)
            waterside.rock(-.207,.247,.062,.217,.277,.125,-.23,'铜像岩座',.897,9)
            seated()
        waterside.dice.setstate(hold)
