"""Procedural granular rubber and brush-cut artificial turf, in metres."""
from surfaces import grid, normal, store, float32, np, Image, ImageDraw, TEX
from math import pi

def build():
    g=np.random.default_rng(24121952)
    def field(n,w,h=None):
        h=h or w
        a=g.normal(0.,1.,(h,w)).astype(np.float32)
        x,y=grid(n);x=x*w;y=y*h
        i=x.astype(np.int32)%w;j=y.astype(np.int32)%h
        u=x-np.floor(x);u=u*u*(3.-2.*u)
        v=y-np.floor(y);v=v*v*(3.-2.*v)
        m=(1.-u)*a[j,i]+u*a[j,(i+1)%w]
        p=(1.-u)*a[(j+1)%h,i]+u*a[(j+1)%h,(i+1)%w]
        return m*(1.-v)+p*v

    n=1024
    fleck=field(n,605)
    grains=field(n,n)
    mid=field(n,233)
    tiny=field(n,898)
    pore=np.clip((-fleck-1.045)*2.47,0,1)
    stone=np.clip((grains-.797)*1.54,0,1)
    wear=field(n,5)*4.64+field(n,21)*2.92+field(n,53)*2.97+field(n,91,14)*1.75
    nicks=field(n,212,84)
    tone=mid*3.52+fleck*6.08+grains*6.11+wear-46*pore+17*stone+tiny*5.27
    tone-=np.clip(nicks-1.817,0.,.947)*37.4
    store('track.jpg',float32([228,224,221])+tone[:,:,None]+mid[:,:,None]*float32([3.7,.12,-1.73]),92)
    normal('track',-pore*.889+stone*.418+mid*.144+fleck*.276+tiny*.152,.969)

    n=1152
    x,_=grid(n)
    thread=field(n,119,25)
    trunk=field(n,518,139)
    stripe=field(n,194,421)
    fibre=field(n,885,679)
    grain=field(n,n)
    contact=np.clip((-thread-1.356)*1.741,0,1)
    direction=np.cos((x*522.+trunk*.427+stripe*.457)*2*pi)
    t=5.33*thread+13.68*fibre+7.37*direction+10.6*grain+8.186*trunk-21.92*contact
    t+=field(n,8)*4.78+field(n,31,7)*3.47
    tint=-4.83*thread+field(n,43)*2.348+fibre*7.18
    store('turf.jpg',float32([226,228,211])+t[:,:,None]+tint[:,:,None]*float32([1.,.23,-.31]),90)
    normal('turf',fibre*.357+direction*.057+stripe*.298+trunk*.141+grain*.184-contact*.243,.882)

    # Painted outdoor court. Broad changes also come from per-vertex wear
    # in the free-throw area rather than a perfectly repeated bright tile.
    n=1024
    grit=field(n,n)
    clump=field(n,512)
    mottling=field(n,28,36)
    brushed=field(n,172,61)
    old=np.clip(-field(n,101,127)-1.173,0,1.)
    high=grit*6.96+clump*8.54+mottling*5.38+brushed*3.053-old*11.87
    high+=field(n,11)*4.194+field(n,4)*6.31
    store('court.jpg',float32([238,235,234])+high[:,:,None]+mottling[:,:,None]*float32([1.89,-.53,-1.13]),89)
    normal('court',grit*.142+clump*.156+old*.193+brushed*.076,1.05)

    # Welded mesh has a visible knuckle at each crossing. The unpainted
    # background retains the wire pigment to prevent a white texture fringe.
    inv=3;size=512
    img=Image.new('RGBA',(size*inv,size*inv),(48,79,60,0))
    d=ImageDraw.Draw(img)
    spacing=32*inv
    for j in range(16):
        a=j*spacing+spacing//2
        d.line((a,0,a,size*inv),fill=(34,78,51,255),width=7)
        d.line((0,a,size*inv,a),fill=(41,83,56,255),width=6)
        for k in range(16):
            v=k*spacing+spacing//2
            d.ellipse((a-6,v-6,a+6,v+6),fill=(51,84,55,255))
    img.resize((size,size),Image.Resampling.LANCZOS).save(TEX/'fieldmesh.png',optimize=True)


    noticeboards()

def noticeboards():
    # Schematic posters on the field fence. All diagrams are drawn from
    # geometry. No names, events, photographs or unreadable text on them.
    for i,colour in enumerate(('#326484','#337964','#526980')):
        im=Image.new('RGB',(1440,1020),'#e9e9e1')
        d=ImageDraw.Draw(im)
        ink='#374858';red='#ba5537';white='#fffcee'
        d.rectangle((0,0,1440,70),fill=colour)
        d.rectangle((0,979,1440,1020),fill=colour)
        d.rectangle((1180,0,1440,70),fill=red)
        for j in range(3):
            u=95+97*j
            d.polygon([(u,159),(u+44,159),(u+98,214),(u+44,269),(u,269),(u+55,214)],fill=red if j==i else colour)
        d.line((443,211,1359,211),fill=colour,width=6)
        def arrow(x,y):
            d.polygon([(x,y-14),(x+30,y),(x,y+14)],fill=red)
        def dot(x,y,r,fill):
            d.ellipse((x-r,y-r,x+r,y+r),fill=fill)
        if i==0:
            # Successive phases of a sprint.
            for j,(x,y,a) in enumerate(((193,716,.38),(536,646,.65),(877,583,.91),(1207,553,1.25))):
                from math import cos,sin
                u=x+147*cos(a);v=y-147*sin(a)
                def limb(pa,pb,pc,tint,width):
                    d.line([pa,pb,pc],fill=tint,width=width,joint='curve')
                    dot(*pb,width//2,tint)
                    dot(*pc,width//2,tint)
                b=(-1)**j
                limb((x,y),(x+b*86,y+72),(x+42*b,y+193 if j==0 else y+155),colour,38)
                limb((u,v),(u-28,765) if j==0 else (u-69*b,v+102),(u+13,904) if j==0 else (u-138*b,v+64),colour,28)
                limb((x,y),((x+u)*.5,(y+v)*.5),(u,v),ink,62)
                dot(u+68*cos(a-.11),v-68*sin(a-.11),35,ink)
                limb((x,y),(x-84*b,y+80),(x-137*b,y+196 if j==0 else y+168),ink,39)
                limb((u,v),(u+68*b,v+97),(u+158*b,v+34),red,26)
                if j<3:arrow(392+j*346,417)
                d.line((x-151,925,x+155,925),fill=ink,width=8)
        else:
            grass=('#74a999' if i==1 else '#799cac')
            d.rectangle((120,315,1320,908),fill=grass,outline=colour,width=10)
            d.rectangle((158,346,1282,877),outline=white,width=7)
            d.line((720,346,720,877),fill=white,width=6)
            d.ellipse((619,511,821,713),outline=white,width=6)
            for side in (1,-1):
                a=720-562*side
                if i==1:
                    for u,v in ((88,104),(203,197)):
                        d.rectangle((min(a,a+side*u),612-v,max(a,a+side*u),612+v),outline=white,width=6)
                    dot(a+side*133,611,8,white)
                else:
                    d.rectangle((min(a,a+side*249),554,max(a,a+side*249),670),outline=white,width=7)
                    x=a+side*249
                    d.ellipse((x-57,555,x+57,669),outline=white,width=6)
                    d.arc((a-234,374,a+234,850),270 if side>0 else 90,450 if side>0 else 270,fill=white,width=7)
                    d.line((a+side*39,565,a+side*39,659),fill=red,width=10)
            for x,y in ((249,582),(430,488),(539,751),(761,582),(977,664),(1100,505)):
                dot(x,y,20,ink)
                dot(x+45,y+31,17,red)
            d.line((453,493,742,580,949,652),fill=red,width=9)
            arrow(937,651)
        im.resize((480,340),Image.Resampling.LANCZOS).save(TEX/f'fieldboard{i}.jpg',quality=93)
