"""图书馆前圆池的池心石雕。轮廓和数量对照春色近景与 2020 航拍。"""
from finishes import *
stone=mat('池心石雕','f3efe1','granite.jpg',1.158,.646)
light=mat('池心石雕 · 磨边','f8f5ed','granite.jpg',1.03,.57)
slit=mat('池心石雕 · 凹槽','bcae98','granite.jpg',.974,.719)
wet=mat('浅盘积水','80a294','ripple.jpg',1.03,.167,norm=.207)

def lathe(profile,n=72,flutes=18):
    for i,((r0,z0,b0,f0),(r1,z1,b1,f1)) in enumerate(zip(profile,profile[1:])):
        def p(a,r,z,f):
            d=r*(1.+f*cos(a*flutes))
            return (d*cos(a),d*sin(a),z)
        for j in range(n):
            a,b=tau*j/n,tau*(j+1)/n
            vs=[p(b,r0,z0,f0),p(a,r0,z0,f0),p(a,r1,z1,f1),p(b,r1,z1,f1)]
            face(stone,vs,[((u-v)*.693,z*.803) for u,v,z in vs],cols=[b0,b0,b1,b1])

def scale_fin(p,q,s=1):
    # Flukes and pectorals have a ridged centre and a soft tip.
    x,y,z=p;u,v,w=q
    mid=mixv(p,q,.47)
    a=(mid[0]+.058,mid[1],mid[2]+.039)
    b=(mid[0]-.036,mid[1],mid[2]-.064)
    c=(mid[0],mid[1]+s*.021,mid[2])
    d=(mid[0],mid[1]-s*.031,mid[2])
    ring=[p,a,q,b]
    for j in range(4):
        face(light,[ring[j],c,ring[(j+1)%4]],t=.973-.067*(j%2))
        face(stone,[ring[(j+1)%4],d,ring[j]],t=.863)

def koi_body(profile,n=16):
    # Sections remain normal to the bent centreline, including the muzzle.
    rings=[]
    for i,(x,z,rx,ry) in enumerate(profile):
        a=profile[max(i-1,0)];b=profile[min(i+1,len(profile)-1)]
        ds=max(.0001,hypot(b[0]-a[0],b[1]-a[1]))
        nx=(b[1]-a[1])/ds;nz=-(b[0]-a[0])/ds
        rings.append([(x+nx*rx*cos(tau*j/n),ry*sin(tau*j/n),z+nz*rx*cos(tau*j/n)) for j in range(n)])
    for i,(a,b) in enumerate(zip(rings,rings[1:])):
        for j in range(n):
            k=(j+1)%n
            vs=[a[k],a[j],b[j],b[k]]
            face(stone,vs,[((u-v)*.683,z) for u,v,z in vs],t=.883+.116*(i/len(profile)))

def small_fish():
    with group('圆池 · 跃鱼',GREEN,asset=True):
        # The six carvings lean towards the centre over a scalloped spray base.
        col(slit,0,0,0,.398,.056,28)
        col(stone,0,0,.053,.386,.089,32,r2=.35)
        for j in range(18):
            a=tau*j/18
            d=.326+.019*cos(a*3)
            oval(light,d*cos(a),d*sin(a),.131,.063,.063,.058+.035*(.5+.5*sin(a*5)),.924,7,4)
        for j in range(8):
            a=tau*j/8
            with at(a=a):
                tube(stone,(.164,0,.106),(.297,0,.275),.097,.044,9)
                oval(light,.263,0,.24,.071,.061,.064,.981,8,4)
        koi_body([(0,.116,.201,.18),(.07,.193,.16,.145),(.129,.279,.096,.088),
                  (.134,.38,.094,.087),(.106,.514,.124,.118),(.049,.636,.152,.143),
                  (-.022,.724,.159,.151),(-.117,.803,.14,.143),(-.197,.826,.116,.132),
                  (-.249,.824,.087,.096),(-.322,.82,.047,.081),(-.335,.82,.023,.048)])
        # Fins on the outer curve, recessed eyes, lip and water outlet.
        for side in (-1,1):
            scale_fin((.059,.074*side,.541),(.193,.255*side,.322),side)
            scale_fin((.041,.038*side,.235),(-.207,.212*side,.323),side)
            oval(slit,-.151,.135*side,.834,.035,.018,.036,.878,8,5)
            oval(light,-.154,.134*side,.836,.022,.023,.023,.986,8,5)
            chain(light,[(-.303,.068*side,.815),(-.236,.102*side,.793),(-.186,.123*side,.769)],.013,6)
            chain(stone,[(.018,.128*side,.725),(-.019,.149*side,.676),(-.15,.134*side,.678)],.016,6)
        scale_fin((.206,0,.618),(.252,0,.413))
        tube('铜',(-.331,0,.823),(-.353,0,.822),.018,N=9,caps=True)
        tube('阴缝',(-.35,0,.823),(-.358,0,.822),.012,N=9,caps=True)

def pedestal():
    disk(stone,0,0,1.422,.408,n=78)
    lathe([(1.479,.289,.467,0),(1.479,.409,.638,0),(1.427,.463,.861,0),
          (1.397,.609,.948,0),(1.388,.627,.969,0),(1.336,.649,1.,0),
          (1.274,.669,.961,0),(.531,.669,.843,0),(.46,.787,.887,0),
          (.397,1.631,.888,.043),(.473,1.721,.839,.032),(.505,1.782,.903,.027),
          (.586,1.838,.865,.022),(.626,1.927,.774,.016),(.932,1.997,.918,.046),
          (1.116,2.089,.912,.03),(1.254,2.196,.934,.016),(1.289,2.274,.94,.009),
          (1.292,2.32,.826,0),(1.359,2.341,.972,0),(1.373,2.404,1.,0),
          (1.228,2.415,.975,0),(1.19,2.316,.827,0),(.346,2.25,.921,0)],n=108)
    disk(wet,0,0,1.208,2.365,.912,n=72)
    # Large vertical fish around the foot of the lower bowl. Their tails
    # meet the carved underside, while their mouths rest on the circular base.
    for i in range(4):
        with at(a=i*tau/4+pi*.235):
            koi_body([(.943,.665,.076,.133),(.922,.754,.158,.217),(.851,.909,.212,.226),
                      (.762,1.079,.195,.206),(.661,1.241,.147,.137),(.599,1.396,.096,.108),
                      (.591,1.537,.082,.089),(.648,1.687,.123,.126),(.801,1.852,.059,.076)])
            oval(stone,.967,0,.738,.188,.205,.067,1.,16,7)
            for s in (-1,1):
                oval(slit,.921,s*.201,.894,.049,.031,.037,.917,11,6)
                oval(light,.927,s*.217,.896,.029,.026,.029,.997,9,6)
                scale_fin((.643,.06*s,1.661),(.744,.278*s,1.995),s)
                scale_fin((.769,.189*s,.961),(.891,.411*s,1.353),s)
                chain(light,[(.759,.144*s,1.226),(.937,.163*s,1.119),(.998,.174*s,.982)],.024,6)
                for j in range(3):
                    chain(stone,[(.773,.141*s,1.08),(.881+j*.031,.13*s,1.367),
                                 (.761+j*.021,.083*s,1.591)],.025,6,.849+j*.048)
    for j in range(56):
        a=tau*j/56
        with at(a=a):
            tube(light,(1.13,0,2.089),(1.275,0,2.242),.022,.038,7)
            oval(light,1.272,0,2.254,.041,.039,.054,.934,8,5)
    for j in range(4):
        with at(a=tau*j/4):
            col(light,.235,0,2.357,.084,.846,16,r2=.064)
            col(stone,.235,0,3.107,.109,.068,12)
    lathe([(.325,2.253,.754,0),(.348,2.414,.843,.015),(.327,2.516,.907,.01),
           (.237,2.544,.944,.017),(.211,3.075,.912,.061),(.356,3.139,.887,.036),
           (.411,3.19,.819,.034),(.48,3.218,.893,.041),(.586,3.291,.918,.044),
           (.657,3.382,.933,.026),(.712,3.514,.954,.017),(.706,3.567,.823,.0),
           (.754,3.589,.978,.0),(.761,3.635,.995,0),(.694,3.655,.937,0),(.553,3.521,.898,0),
           (.151,3.447,.938,0)],n=96,flutes=16)
    disk(wet,0,0,.656,3.611,.886,n=42)
    for i in range(28):
        with at(a=tau*i/28):
            tube(light,(.627,0,3.346),(.709,0,3.521),.023,.032,7)
            oval(stone,.711,0,3.52,.026,.032,.041,.981,9,4)
    lathe([(.192,3.548,.873,0),(.193,3.691,.917,.021),(.141,3.754,.957,.027),
           (.126,3.922,.946,.056),(.177,3.958,.907,.014),(.195,4.081,.862,.071),
           (.267,4.108,.89,.044),(.253,4.191,.943,.096),(.163,4.267,.974,.14),
           (.033,4.306,.971,.012)],n=64,flutes=12)
    col('铜',0,0,4.289,.026,.048,12)

def sculpture(x,y):
    small_fish()
    with assembly('N1'),group('圆池 · 双层石盘与六尾跃鱼',GREEN,*P(x,y)):
        pedestal()
        for j in range(6):
            a=tau*j/6
            with at(a=a):
                place('圆池 · 跃鱼',4.347,0,.357)
                for i in range(4):
                    z=.402+.002*i
                    ring('倒影',4.347,0,.443+.139*i,.009,z,.39+i*.482,3.028+i*.635,20)
                col('铜',4.347,0,.324,.057,.073,12)
        for a in (1.8,4.941):
            with at(a=a):box('铜',1.691,0,.357,2.653,.039,.055,.726)
