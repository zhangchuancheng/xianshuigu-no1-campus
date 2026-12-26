"""Procedural, tileable surface maps, cladding, glazing and lettering."""
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from finishes import *
import time
noise=np.random.default_rng(20260410)
dice=random.Random(20260421)
def float32(a):return np.asarray(a,dtype=np.float32)
def tile_noise(n,f,g=None):
    g=f if g is None else g
    r=noise.normal(0,1,(g,f)).astype(np.float32)
    u=np.arange(n,dtype=np.float32)/n*f;v=np.arange(n,dtype=np.float32)/n*g
    x=(u.astype(int)%f)[None,:];y=(v.astype(int)%g)[:,None]
    dx=(u-np.floor(u))[None,:];dy=(v-np.floor(v))[:,None]
    dx=dx*dx*(3-2*dx);dy=dy*dy*(3-2*dy)
    a=r[y,x]*(1-dx)+r[y,(x+1)%f]*dx
    b=r[(y+1)%g,x]*(1-dx)+r[(y+1)%g,(x+1)%f]*dx
    return a*(1-dy)+b*dy
def stone(n):
    return sum(tile_noise(n,j)*(j**-.30) for j in [3,5,12,26,53,127,321])
def grid(n):
    x=np.arange(n,dtype=np.float32)/n
    return x[None,:],x[:,None]
def mortar(u):return abs((u+.5)%1-.5)
def rgb(a):return np.clip(a,0,255).astype(np.uint8)
def store(k,val,q=91):
    im=Image.fromarray(rgb(val))
    im.save(TEX/k,quality=q,subsampling=0,optimize=True)
def albedo(name,base,a,extra=0.):
    store(name+'.jpg',float32(base)+a[:,:,None]+extra)
def normal(name,A,strength):
    x=(np.roll(A,1,1)-np.roll(A,-1,1))*strength*.5
    y=(np.roll(A,-1,0)-np.roll(A,1,0))*strength*.5
    z=np.ones_like(x)
    u=127.25/np.sqrt(x*x+y*y+1.0)
    store(name+'_n.jpg',np.stack((127.5+x*u,127.5+y*u,127.5+u),axis=2),87)
def floors():
    n=1024
    xx,yy=grid(n)
    fine=tile_noise(n,n);blob=stone(n);pore=tile_noise(n,373)
    line=tile_noise(n,39)*.00048+fine*.00011
    band=np.minimum(mortar(xx*14),mortar(yy*26)*.55)
    edge=np.clip(.9-band*37,0,1)
    panel=noise.normal(0,2.42,(26,14))[(yy*26).astype(int),(xx*14).astype(int)]
    wall=blob*3.6+fine*2.15+panel-edge*46+tile_noise(n,151,6)*1.87
    albedo('wall',[235,235,230],wall)
    normal('wall',fine*.019-edge*.74,1.3)
    albedo('chalk',[247,247,247],fine*4.47+blob*3.84)
    normal('chalk',fine*.21+blob*.26,1.03)
    ure=tile_noise(n,192)
    albedo('granite',[244,244,244],fine*16.47+blob*5.84+pore*9.0+ure*6.29)
    ridges=np.minimum(mortar(xx*7),mortar(yy*3)*.63)
    tris=np.clip(1.-ridges*45,0,1)
    shade=9.*np.sin(xx*tau*7)-10*np.cos(yy*tau*3)
    albedo('tiles',[232,232,232],shade+blob*4.+fine*7.7-47*tris)
    normal('tiles',shade*.26-tris*.61+fine*.026,.92)
    # The large poured slabs along the courts have thin expansion joints and weathering.
    n=1536
    u,v=grid(n)
    rng=tile_noise(n,n);s=stone(n)
    e=tile_noise(n,53)*.00046+tile_noise(n,236)*.00021
    xy=np.minimum(mortar(u*2+e),mortar(v*2+e))
    joints=np.clip(1-xy*248,0,1)
    dust=np.exp(-xy*44)
    grit=tile_noise(n,469)
    cracks=np.clip((-grit-1.68)*2.37,0,1)
    streaks=tile_noise(n,219,25)
    ground=s*11.7+rng*8.7+grit*6.2+streaks*1.35-80*joints-13*dust-20*cracks
    albedo('pavement',[196,189,175],ground)
    normal('pavement',s*.38+rng*.112+grit*.182-1.68*joints-cracks*.24,1.3)
    uu=10*u+.5*((v*20).astype(int)%2)
    gap=np.minimum(mortar(uu),.5*mortar(v*20))
    edge=np.clip(1-gap*37,0,1)
    p=noise.uniform(-11,11,size=(20,10))[(v*20).astype(int),uu.astype(int)%10].astype(np.float32)
    a=rng*9.2+grit*5.35+p+s*6.6-53*edge-7*cracks
    albedo('pavers',[210,208,199],a)
    normal('pavers',-edge*.782+p*.007+grit*.101+rng*.061,1.13)
    n=768
    u,v=grid(n);a=tile_noise(n,n);b=tile_noise(n,314);p=stone(n)
    albedo('court',[246,245,241],a*7.1+b*7.8+p*6.9-17*np.maximum(0,p-1.04))
    normal('court',a*.086+b*.141,1)
    w=tile_noise(n,9,36)+tile_noise(n,27,89)*.45+tile_noise(n,53,142)*.155
    albedo('ripple',[244,245,242],w*4.7)
    normal('ripple',w,.82)

def grass():
    n=1024
    x,y=grid(n);base=stone(n);s=tile_noise(n,9)
    hue=tile_noise(n,55)*5+tile_noise(n,7)*5.55
    A=base*11.+s*5.+tile_noise(n,200)*8.+tile_noise(n,n)*13.
    px=float32([105,133,61])+A[:,:,None]+hue[:,:,None]*float32([1.11,.52,-.32])
    im=Image.fromarray(rgb(px))
    d=ImageDraw.Draw(im)
    for j in range(102000):
        u=dice.randrange(n);v=dice.randrange(n);r=dice.uniform(1.9,10.8)
        a=dice.random()*tau
        if j%3==1:a+=.7
        c=dice.uniform(-36,36)+A[v,u]*.69
        col=(int(104+c+dice.uniform(-9,13)),int(134+c),int(62+c))
        dx=r*cos(a);dy=r*sin(a)
        d.line((u,v,u+dx*.74,v+dy*.63,u+dx,v+dy),fill=col,width=1 if j%9 else 2)
    im.save(TEX/'lawn.jpg',quality=92,subsampling=0)
    normal('lawn',float32(im)[:,:,1]*.019,.98)
    B=tile_noise(n,n)*11+tile_noise(n,567)*12+base*4.+s*3.1
    albedo('turf',[240,246,230],B)
    normal('turf',B*.014,.85)
    # Cut box hedge: dense overlapping leaflets, with relief at the edge from real twig meshes.
    hedge=Image.new('RGB',(n,n),(52,72,29))
    d=ImageDraw.Draw(hedge)
    for j in range(37800):
        u=dice.randrange(n);v=dice.randrange(n)
        r=dice.uniform(2.8,12.3);a=dice.random()*tau
        dx=r*cos(a);dy=r*sin(a);c=dice.uniform(-24,21)+base[v,u]*12.+(j/37800.)**3*32
        col=(max(0,int(57+c)),max(0,int(86+c*1.14)),max(0,int(27+c*.73)))
        hi=tuple(int(t*1.157) for t in col)
        d.polygon([(u-dx,v-dy),(u+.45*dy,v-.45*dx),(u+dx,v+dy),(u-.53*dy,v+.54*dx)],fill=col)
        d.polygon([(u-dx,v-dy),(u+.45*dy,v-.45*dx),(u+dx,v+dy)],fill=hi)
    hedge.save(TEX/'hedge.jpg',quality=94)
    normal('hedge',float32(hedge)[:,:,1]*.017,.77)
def glass():
    n=1024
    u,v=grid(n)
    out=np.zeros((n,n,3),dtype=np.float32)
    for i in range(4):
        for j in range(4):
            x,y=grid(256)
            light=tile_noise(256,4,5)*4.0
            tint=dice.choice([(46,67,80),(48,72,82),(52,68,79),(64,81,90),(72,93,106),(57,79,91)])
            left=dice.uniform(-.3,.31)
            right=dice.uniform(.72,1.21)
            if j==i:left=dice.uniform(.47,.66)
            if i+j==4:left=.02;right=.99
            mask=(x<left+y*.076*np.sin(y*2.7))|(x>right-.04*y)
            curtain=(np.sin((x+y*.017)*181)*6+np.sin(x*37+y)*14+light+38)*mask
            curtain+=np.maximum(0.,.3-y)*25
            lining=np.minimum(mortar(x),mortar(y))
            ambient=np.clip(lining*23,0,1)
            shading=light+curtain*1.22+np.cos(y*3.7)*4.8+tile_noise(256,256)*1.51
            color=(float32(tint)+shading[:,:,None])*((ambient*.22+.78)[:,:,None])
            out[j*256:j*256+256,i*256:i*256+256]=color
    store('window.jpg',out)
    img=Image.new('RGB',(1024,1024),'#cbbda7')
    d=ImageDraw.Draw(img)
    for i in range(4):
        for j in range(4):
            x=i*256;y=j*256
            d.rectangle((x+31,y+50,x+228,y+202),fill='#a49a89')
            d.rectangle((x+37,y+62,x+219,y+197),fill='#e3dfd3')
            for k in range(3):
                u=x+43+58*k
                col=dice.choice(['#54616b','#627785','#364954','#90928d','#847d75'])
                d.rectangle((u,y+70,u+52,y+191),fill=col)
                d.line((u,y+112,u+52,y+112),fill='#c1c0b1',width=5)
                if dice.random()<.4:d.rectangle((u+4,y+123,u+45,y+189),fill='#86878a')
            d.rectangle((x+25,y+200,x+222,y+211),fill='#d6c7b4')
            d.line((x+5,y+253,x+255,y+253),fill='#b0a492',width=6)
            if i%2:
                d.rectangle((x+167,y+199,x+242,y+245),fill='#e9dfce')
                d.ellipse((x+169,y+201,x+210,y+244),fill='#88877e')
    px=float32(img)+tile_noise(n,64,2)[:,:,None]*4.+stone(n)[:,:,None]*4.
    store('tower.jpg',px)
def cutouts():
    for k,col,step,wd in [('wire',(48,66,55,255),32,2),('net',(228,230,218,255),51.2,3)]:
        im=Image.new('RGBA',(512,512),(*col[:3],0))
        d=ImageDraw.Draw(im)
        for j in range(int(512/step)):
            a=j*step
            d.line((a+2,0,a+2,512),fill=col,width=wd)
            d.line((0,a+2,512,a+2),fill=col,width=wd)
        im.save(TEX/(k+'.png'),optimize=True)
    u,v=grid(256);d=np.sqrt((u-.5)**2+(v-.5)**2)*2
    arr=np.zeros((256,256,4),np.uint8);arr[:,:,3]=rgb(np.clip(1-d,0,1)**2*158)
    Image.fromarray(arr).save(TEX/'shadow.png')
def lettering():
    from portico import fabric
    fabric()
    fonts={'calli':'STXINGKA.TTF','kai':'simkai.ttf','hei':'msyhbd.ttc','roman':'times.ttf'}
    def colors(tag):
        return {'red':('#bb4730','#481e16','#eb9363'),'gold':('#dfb167','#674122','#ffebb0'),'bronze':('#bc8239','#774e2a','#e0b361'),
                'dark':('#413831','#a1977c','#6d6652'),'white':('#efe8d9','#e6d9ca','#fff7eb'),
                'green':('#21493e','#3c3529','#598270')}[tag]
    for k,(file,txt,style,f,aspect) in signs.items():
        hh=216;ww=min(3072,int(aspect*hh))
        a,b,c=colors(style)
        im=Image.new('RGBA',(ww,hh),a+'00');d=ImageDraw.Draw(im)
        size=int(min(hh*1.06,ww/len(txt)*.994))
        if f=='roman':size=186
        font=ImageFont.truetype('C:/Windows/Fonts/'+fonts[f],size)
        def print_text(dx,dy,col,sw):
            if f!='roman':
                for i,ch in enumerate(txt):
                    x=(i+.5)*ww/len(txt)
                    d.text((x+dx,hh*.487+dy),ch,fill=col,font=font,stroke_width=sw,stroke_fill=col,anchor='mm')
            else:
                d.text((ww*.5+dx,hh*.46+dy),txt,fill=col,font=font,stroke_width=sw,anchor='mm')
        if f=='calli':
            print_text(2,3,b,1)
            print_text(-1,-1,c,0)
            print_text(0,0,a,0)
        else:
            print_text(3,4,b,4)
            print_text(-1,-2,c,2)
            print_text(0,0,a,1)
        im.save(TEX/file,optimize=True)
def roof_membrane():
    # Weathered mineral-finished roofing. A private seed keeps the other
    # surface generators deterministic, including during a partial rebuild.
    global noise
    previous=noise
    try:
        noise=np.random.default_rng(19641225)
        n=1024
        # Long mottled streaks along the roll, small exposed aggregate, light
        # sealant and darker zones around the edge of a repaired patch.
        low=tile_noise(n,6,5)+tile_noise(n,12,9)*.493
        blot=tile_noise(n,21,16)+tile_noise(n,38,30)*.831+tile_noise(n,73,50)*.493
        chips=tile_noise(n,138,99)*.681+tile_noise(n,235,208)*.381
        grain=tile_noise(n,n)
        seal=np.clip(1.91*(blot+.492*low+.461*chips-1.046),0.,1.)
        border=np.minimum(seal,1-seal)
        dark=np.clip(2.16*(-low-.313*blot-1.19),0.,1.)
        tone=low*10.122+blot*7.072+chips*9.081+grain*8.517+seal*31.84-border*26.142-dark*17.257
        tone+=tile_noise(n,122,19)*3.581+tile_noise(n,14,46)*2.135
        tint=low[:,:,None]*float32([2.017,.974,-.726])
        store('bitumen.jpg',float32([209,209,210])+tone[:,:,None]+tint,90)
        normal('bitumen',.204*grain+.136*chips+.231*seal+.075*blot,.793)
    finally:
        noise=previous

def materials():
    roof_membrane()
    floors()
    grass()
    glass()
    cutouts()
    condenser_surface()
    plant_surfaces()
    import walk_surface
    walk_surface.material()
    import sports_finish
    sports_finish.build()
    import residences
    residences.material()
    import teaching
    teaching.paper()
    import avenue
    avenue.texture()

def condenser_surface():
    size=512
    x,y=grid(size)
    dx=x-.352;dy=(y-.5)*.673
    r=np.sqrt(dx*dx+dy*dy)
    angle=np.arctan2(dy,dx)
    # Several concentric wire rings and radial ties above the fan blades.
    fan=.77+.108*np.cos(angle*4.+r*16.0)
    plate=204.6+7*np.cos(y*1.54)+5*np.cos(x*1.47)
    px=np.where(r<.298,fan*85.,plate)
    px=np.where((r<.313)&(r>.29),153.,px)
    mask=((mortar(r*61)<.101)|(mortar(angle*18./tau)<.036))&(r<.289)
    px=np.where(mask,188.,px)
    px=np.where(r<.059,175.,px)
    px=np.where((x>.689)&(x<.693),108.,px)
    px=np.where((x>.816)&(x<.93)&(y>.47)&(y<.483),121.,px)
    px=np.where((x>.81)&(x<.937)&(y>.412)&(y<.465),95.,px)
    px=np.where((x>.759)&(x<.955)&(y>.551)&(y<.756)&(mortar(y*66)<.23),139.,px)
    for u in [.021,.977]:
        for v in [.035,.965]:
            px=np.where((x-u)**2+(.673*(y-v))**2<.000051,93.,px)
    rng=np.random.default_rng(1834)
    px+=rng.normal(0,2.96,(size,size))
    store('condenser.jpg',np.stack((px*1.018,px*1.01,px*.986),axis=2),96)

def plant_surfaces():
    # Petal blade, lateral veins and tiny radial striations. The normal of
    # the folded surface comes from the mesh rather than an outline cutout.
    u,v=grid(256)
    p=u-.5;h=1.-v
    rng=np.random.default_rng(227913)
    f=rng.normal(0,2.87,(256,256))
    a=np.arctan2(p,h+.163)
    warp=a+.013*np.sin(h*19.+p*5.7)+.022*np.sin(9.*p-h*4.)
    ridges=-11.*np.exp(-mortar(warp*8.1)**2*84.)-6.*np.cos(a*171.+np.sin(h*11))
    veins=(1-h)*ridges+f
    pigment=np.exp(-(h/.39)**2)*np.exp(-(p/.309)**2)
    store('satin.jpg',np.stack([254.+f+veins*.21,254.+veins-pigment*83.,253.+veins*.64-pigment*41.],axis=2),96)
    g=np.abs(p)
    stripes=2.*np.exp(-mortar((h-g*.469-.167*p*p)*10)**2*91)
    center=39*np.exp(-g*97.)
    field=213.+f+19.*(1.-g)+center+stripes*9.+np.sin(h*53.+g*29.)*3.2
    store('veins.jpg',np.stack([field*.957,field,field*.931],axis=2),95)

if __name__=='__main__':
    materials()
