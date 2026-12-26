"""海棠近景。按枝杈和短果枝布置花梗、花萼、花瓣和幼叶。"""
from finishes import *
rng=random.Random(87401)
r=rng.uniform
mat('海棠 · 花冠','fffdfa','satin.jpg',rough=.75,kind='bloom')
mat('海棠 · 红蕾','f2a9bb',rough=.68,kind='bloom')
mat('海棠 · 枝节','974c42',rough=.77)
mat('海棠 · 雄蕊','fff5d1',rough=.84,kind='bloom')
mat('海棠 · 花药','eb9629',rough=.61,kind='bloom')
mat('海棠 · 初叶','acbc56','veins.jpg',rough=.729,kind='bloom')
mat('海棠 · 栗芽','b87342',rough=.773)
mat('海棠 · 萼片','718137',rough=.81,kind='bloom')
mat('海棠 · 木质','9f7b61','bark_brown_01.jpg',.664,rough=.857,norm=.328)
mat('海棠 · 零落','fffaff','satin.jpg',rough=.715,kind='bloom')

def basis(az,elevation):
    d=(cos(az)*cos(elevation),sin(az)*cos(elevation),sin(elevation))
    u=(-sin(az),cos(az),0.)
    return d,u,cross(d,u)
def rotate(base,u,v,w):
    def point(x,y,z):
        return (base[0]+u[0]*x+v[0]*y+w[0]*z,base[1]+u[1]*x+v[1]*y+w[1]*z,base[2]+u[2]*x+v[2]*y+w[2]*z)
    return point
def pal(a,b,t):
    return tuple(mix(i,j,t) for i,j in zip(a,b))
def petal(P,angle,L,mature,tint,loose=False):
    # A folded bowl-shaped petal. The ends are offset, with a shallow notch.
    base='海棠 · 零落' if loose else '海棠 · 花冠'
    ca=cos(angle);sa=sin(angle)
    length=L*r(.87,1.109)
    shoulder=r(.41,.539)
    shift=r(-.14,.122)
    lift=r(.049,.247)
    dark=pal((.909,.197,.34),tint,.319 if mature>.77 else .117)
    profile=[(.061,.041),(.204,.392),(.391,.737),(.59,.962),(.708,1.),(.856,.876),(.948,.611),(.988,.286),(1.,.089)]
    above=None
    for s,(t,w) in enumerate(profile):
        row=[]
        for side in [-1.,-.391,.391,1.]:
            k=t+.015*side+.009*side*side*(t**2)-.016*(s==8 and abs(side)<.4)
            f=k*(.56+.44*mature)
            g=side*shoulder*w+shift*t*t
            z=(1.24-1.07*mature)*t*t+lift*t+.076*side*side*sin(t*pi*.79)-.082*side*t
            if loose:z=.172*z+.128*(1.-t)**2
            color=pal(dark,tint,min(1.,t*1.414))
            row.append((P(length*(ca*f-sa*g),length*(sa*f+ca*g),length*z),
                       (.5+.486*side*w,t*.98+.01),color))
        if above:
            for j in [0,1,2]:
                q=[above[j],row[j],row[j+1],above[j+1]]
                face(base,[p[0] for p in q],[p[1] for p in q],cols=[p[2] for p in q])
        above=row

def flower(p,az,el,rad,openness,variant):
    d,u,v=basis(az,el)
    P=rotate(p,u,v,d)
    b=mul(d,-rad*.21)
    tube('海棠 · 萼片',add(p,b),p,.00198,rad*.172,5)
    if openness<.21:
        # Crimson bud inclines away from the stalk. Five overlapping sepals.
        n=8
        prior=None
        for level,w,tint in [(-.128,.068,(.57,.27,.143)),(.175,.29,(.69,.258,.256)),
                             (.477,.328,(.921,.371,.68)),(.727,.211,(1.,.548,.78)),
                             (.833,.017,(1.,.849,.921))]:
            ring=[]
            for j in range(n):
                f=tau*j/n
                ring.append(P(w*rad*cos(f),w*rad*sin(f),level*rad))
            if prior:
                for j in range(n):
                    t=j-1
                    face('海棠 · 红蕾',[prior[t],prior[j],ring[j],ring[t]],
                         cols=[old,old,tint,tint])
            old=tint;prior=ring
        for j in range(5):
            a=j*2.4
            face('海棠 · 萼片',[P(0,0,-.12*rad),P(rad*.284*cos(a-.53),rad*.284*sin(a-.53),rad*.17),
                 P(rad*.341*cos(a),rad*.341*sin(a),rad*.41),P(rad*.278*cos(a+.53),rad*.278*sin(a+.53),rad*.174)],t=.929)
        return
    first=r(-pi,pi)
    tint=rng.choice([(1.,.791,.839),(1.,.719,.79),(1.,.949,.967),(1.,.827,.87),(1.,.856,.909)])
    tint=pal(tint,(1.,.49,.719),variant*.21+(1.-openness)*.21)
    for i in range(5):
        a=first+tau*i/5+r(-.068,.08)
        petal(P,a,rad,openness,tint)
    # Short centre and a ring of fine cream filaments with ochre anthers.
    reach=rad*(.412+.241*(1.-openness))
    for j in range(9):
        a=first+2.4*j
        offset=rad*r(.149,.328)*openness
        base=P(rad*.064*cos(a),rad*.064*sin(a),-.0009)
        tip=P(offset*cos(a),offset*sin(a),reach*r(.702,1.178))
        tube('海棠 · 雄蕊',base,tip,.00046,.000252,3)
        side=(.00083*cos(a),.00083*sin(a),.00036)
        tube('海棠 · 花药',sub(tip,side),add(tip,side),.00065,.00056,4)
    tube('海棠 · 雄蕊',p,P(0,0,.46*rad),.00069,.000411,4)
def blade(p,a,el,L,tint):
    axis,u,v=basis(a,el)
    P=rotate(p,axis,u,v)
    tilt=r(-.21,.172);w=r(.228,.305)
    prior=None
    for i,k in enumerate([0.,.124,.29,.47,.59,.721,.823,.956,1.]):
        half=[.02,.627,.963,1.,.877,.652,.442,.11,.001][i]*w
        row=[]
        for t in [-1,0,1]:
            row.append((P(k*L,t*L*half,L*(tilt*k*k+.177*sin(k*pi)+.053*abs(t)*sin(k*pi))),
                    (t*.482+.5,k*.977+.011),mul(tint,.78+.218*sin(k*pi*.81))))
        if prior:
            for j in range(2):
                q=[prior[j],row[j],row[j+1],prior[j+1]]
                face('海棠 · 初叶',[a[0] for a in q],[a[1] for a in q],cols=[a[2] for a in q])
        prior=row

def spur(n):
    # Short twig with a corymb; the base sits on an actual woody branch.
    name='海棠花簇 · '+str(n+1)
    with group(name,TREE,asset=True,detail='bud',shadow=True):
        first=r(0,tau)
        stem=(0,0,0)
        head=mul(basis(first,r(-.237,1.267))[0],r(.047,.106))
        mid=add(mixv(stem,head,.521),(.009,-.009,.013))
        shoot([stem,mid,head],[.00217,.00189,.0014],6,'海棠 · 枝节',4)
        oval('海棠 · 栗芽',*stem,.00314,.00313,.00334,.83,7,4)
        for j in range(rng.randrange(4,9)):
            start=mixv(stem,head,r(.082,.871))
            angle=first+2.4*j
            inc=r(-.73,.946)
            q=add(start,mul(basis(angle,inc)[0],r(.009,.027)))
            tube('海棠 · 栗芽',start,q,.00121,.00069,3)
            tint=rng.choice([(.732,.721,.402),(.859,.967,.718),(.628,.745,.58),(1.,.804,.641),(.967,1.,.674)])
            blade(q,angle,inc+r(-.14,.27),r(.041,.084),tint)
        count=rng.randint(4,7)
        for j in range(count):
            angle=first+j*2.4
            inc=r(-1.18,1.09)
            if not j:inc=r(-.33,.67)
            q=add(head,mul(basis(angle,inc)[0],r(.033,.067)))
            mid=add(mixv(head,q,.56),(0,0,.008))
            tube('海棠 · 枝节',head,mid,.00122,.00084,3)
            tube('海棠 · 栗芽',mid,q,.00088,.00109,3)
            open_factor=r(.648,1) if j<3 else (r(.361,.765) if j==4 else .114)
            flower(q,angle,inc+r(-.293,.257),r(.0187,.0286) if j<3 else r(.0131,.0216),open_factor,n%2)
    return name

def shoot(points,radii,sides=7,material='海棠 · 木质',steps=3):
    # Cubic Hermite centreline with a transported cross-section. Shared
    # rings keep curved twigs watertight even when seen against the sky.
    seg=[dist(a,b) for a,b in zip(points,points[1:])]
    tangents=[unit(sub(points[1],points[0]))]
    for a,b,c in zip(points,points[1:],points[2:]):
        tangents.append(unit(add(unit(sub(b,a)),unit(sub(c,b)))))
    tangents.append(unit(sub(points[-1],points[-2])))
    sweep=[]
    for i,L in enumerate(seg):
        for k in range(steps):
            t=k/steps
            p=mixv(points[i],points[i+1],t*t*(3-2*t))
            tangent=add(mul(tangents[i],(t-1)**2*t*L*.951),mul(tangents[i+1],(t-1)*t*t*L*.951))
            sweep.append((add(p,tangent),mix(radii[i],radii[i+1],t)))
    sweep.append((points[-1],radii[-1]))
    ring=None
    t=0.
    w=(0.,0.,1.) if abs(tangents[0][2])<.998 else (0.,1.,0.)
    for i,(p,rad) in enumerate(sweep):
        d=unit(sub(sweep[min(len(sweep)-1,i+1)][0],sweep[max(0,i-1)][0]))
        u=unit(cross(w,d));w=cross(d,u)
        F=rotate(p,u,w,d)
        current=[F(cos(a)*rad,sin(a)*rad,0.) for a in seql(0,tau,sides+1)]
        if ring:
            before=t
            tex_fac=.617 if material=='斑驳浅皮' else 1.16 if material=='高枝褐皮' else 2.27
            t+=dist(sweep[i-1][0],p)*tex_fac
            for k in range(sides):
                face(material,[ring[k+1],ring[k],current[k],current[k+1]],
                     uvrect(-.68/sides,t-before,(k+1)*.68/sides,before),t=.923+.076*sin(k*1.73))
        ring=current
def bough(index):
    key='海棠低枝 · '+str(index+1)
    spine=[(0,0,0)];radii=[.057]
    points=[]
    with group(key,TREE,asset=True,detail='bough'):
        length=r(2.04,2.84)
        for j in range(1,12):
            k=j/11
            last=spine[-1]
            pt=(length*k,r(-.057,.081)+sin(k*8+index)*.146,r(-.04,.04)+k*2.998-k*k*2.371)
            width=.057 if j==1 else old_width
            old_width=width*r(.671,.864)
            radii.append(old_width)
            spine.append(pt)
        shoot(spine,radii,9)
        for j in range(4,12):
            origin=spine[j]
            angle=r(.473,1.39)*(-1)**j
            reach=r(.478,.827)
            theta=r(-.46,.227) if j>7 else r(.091,.607)
            twig=[origin];widths=[.0113]
            for i in range(1,6):
                t=i*.2
                gain=.571 if i<5 else 1.
                offset=mul(basis(angle+r(-.124,.13)*gain,theta+r(-.132,.116)*gain)[0],t*reach)
                pt=add(origin,add(offset,(0,0,(.263-.288*t)*t)))
                twig.append(pt);widths.append(.0113-.0089*t)
                if i>1:
                    # The farthest twig goes down a little with its flowers.
                    ray=angle+(-1)**i*r(.604,1.398)
                    end=add(pt,mul(basis(ray,r(-.673,.962))[0],r(.124,.331)))
                    middle=add(mixv(pt,end,.47),(.011*sin(ray),.013*cos(ray),.021))
                    shoot([pt,middle,end],[.00342,.00282,.00135],5,'海棠 · 枝节')
                    points.append((end,ray))
                    if i==5 or j>8:points.append((pt,angle))
                if i==5:
                    end=add(pt,mul(basis(angle,r(-.401,.271))[0],.117))
                    tube('海棠 · 枝节',pt,end,.0026,.00126,4)
                    points.append((end,angle))
            shoot(twig,widths,7)
    return key,points
def leaf_litter():
    for j in range(3):
        with group('花瓣 · 飘落'+str(j),BUSH,asset=True,detail='drift',shadow=False):
            tint=rng.choice([(1.,.789,.856),(1.,.866,.918),(1.,.647,.781)])
            petal(lambda x,y,z:(x-.011,y,z),0,.022,.963,tint,True)

def detail(forks):
    # Clear corridors on public walks. The pendant clusters sit along the edge
    # of planted beds and over the ends of the branches.
    spurs=[spur(i) for i in range(6)]
    shoots=[bough(i) for i in range(3)]
    leaf_litter()
    accents=[
        (747,472,.376,2.09),(769.3,468,2.36,2.13),(792,466,1.741,2.16),
        (806,465,1.908,2.09),(827,473,1.86,2.24),(862,464,2.36,2.153),
        (832.5,502.1,-1.859,2.267),(746.1,433,.047,2.08),(747.2,457,.366,2.28),
        (700,413,1.543,2.154),(667,500,-1.21,2.12),(687,503,-1.573,2.117),
        (769.3,468,1.171,2.196),(823,555,2.933,2.16),(791,531,-.647,2.1),
        (861,651,1.08,2.11),(758,650,2.047,2.18),(702,653,1.471,2.154),
        (784,725,2.407,2.31),(726,723,-.63,2.056),(944.42,421.54,.161,2.11)
    ]
    trees=[s for s in locations if s[0] in ('海棠0','海棠1','海棠2')]
    for i,(u,v,a,target) in enumerate(accents):
        if not trees:break
        s=min(trees,key=lambda t:dist(P(u,v)[:2],t[1:3]))
        if dist(P(u,v)[:2],s[1:3])>.241:continue
        x,y,z=forks[s[0]]
        theta=s[4]
        root=(s[1]+x*s[5]*cos(theta)-y*s[6]*sin(theta),s[2]+x*s[5]*sin(theta)+y*s[6]*cos(theta),s[3]+z*s[7])
        stretch=r(.845,1.083)
        vertical=max(.553,min(1.271,(target-root[2])/.65))
        key,tips=shoots[i%3]
        place(key,*root,a,(stretch,stretch,vertical))
        with at(*root,a):
            for tip,ang in tips:
                size=r(.813,1.216)
                place(rng.choice(spurs),tip[0]*stretch,tip[1]*stretch,tip[2]*vertical,
                      ang+r(-2.12,2.238),size,(1.,r(.925,1.),r(.937,1.)))
    drift=random.Random(2945)
    # Static Blender pose and web animation share the same points and scale.
    for k,x,y,z,a,w,d,h,*_ in trees:
        for i in range(drift.randrange(4,16)):
            angle=drift.uniform(-pi,pi)
            radius=w*drift.uniform(.897,2.63)
            top=h*drift.uniform(2.227,3.575)
            progress=drift.uniform(0.,1.)
            place('花瓣 · 飘落'+str(i%3),x+radius*cos(angle),y+radius*sin(angle),mix(.22,top,progress),
                  angle,drift.uniform(.701,1.25))
