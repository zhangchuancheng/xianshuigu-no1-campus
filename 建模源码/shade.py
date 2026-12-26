"""Analytic near-ground sky occlusion map for the realtime viewer."""
from surfaces import *
import json
def shade():
    d=json.loads((BUILD/'campus.json').read_text(encoding='utf8'))
    pp=7.5
    width,height=int(480*pp),int(400*pp)
    a=np.ones((height,width),dtype=np.float32)
    def apply(x,y,w,h,c,s,k,amount,radius,alpha=0):
        dx0=abs(w*c)+abs(h*s)+radius*4;dy0=abs(h*c)+abs(w*s)+radius*4
        x0=max(0,int((x-dx0+240)*pp));x1=min(width,int((x+dx0+240)*pp)+1)
        y0=max(0,int((y-dy0+200)*pp));y1=min(height,int((y+dy0+200)*pp)+1)
        if x0>=x1 or y0>=y1:return
        dx=(np.arange(x0,x1,dtype=np.float32)[None,:]+.5)/pp-240-x
        dy=(np.arange(y0,y1,dtype=np.float32)[:,None]+.5)/pp-200-y
        u=abs(c*dx+s*dy)-w;v=abs(-s*dx+c*dy)-h
        if k in ['round','trunk']:dist=np.maximum(0,np.sqrt(dx*dx+dy*dy)-w)
        else:dist=np.sqrt(np.maximum(u,0)**2+np.maximum(v,0)**2)
        sheet=a[y0:y1,x0:x1]
        hit=amount*np.exp(-dist/radius)
        sheet[:]=np.minimum(sheet,1.-hit)*(1.-alpha*hit)
    for raw in d['walls']:
        p=raw[:7]
        x,y,w,h,c,s,k=p
        if k=='fence':apply(*p,.25,.176)
        elif k=='post':apply(*p,.51,.21)
        elif k=='trunk':apply(*p,.63,.43)
        elif k=='hedge':apply(*p,.62,.56)
        elif k=='pond':continue
        elif min(w,h)>1:
            apply(*p,.47,2.24)
            apply(*p,.82,.31)
        else:apply(*p,.49,.41)
    for key,x,y,z,a0,sx,sy,sz,*_ in d['sites']:
        detail=d['meshes'][key]['detail']
        if detail in ['hero','tree','far']:
            apply(x,y,.25,.25,1,0,'round',.22,3.35*sx,.36)
        elif key.startswith('花灌木'):apply(x,y,.26*sx,.26*sx,1,0,'round',.57,.29*sx,.21)
        elif key.startswith('草坪簇'):apply(x,y,.16*sx,.16*sx,1,0,'round',.37,.094*sx)
    Image.fromarray(rgb(a*255)).save(TEX/'groundao.png',optimize=True)
if __name__=='__main__':shade()
