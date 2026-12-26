"""对原始校图的一层可逆校正。原始地块、碰撞体与资源保持不变。
所有平移均以米为单位。转角顺时针为正。室外场景由一份校正表驱动。
"""
from pathlib import Path
from math import sin,cos,radians,isfinite
import json,os

S=.478
SOURCE=Path(__file__).with_name('位置校正.json')
# Additional anchors are intentionally independent. The owner of a building
# does not also own the adjacent pond, bench, road, flower beds or pergola.
FEATURES={
    'E1':('北拱门',906.94,491.365,['北拱门 · 通行拱廊']),
    'E2':('南拱门',903.91,672.145,['南拱门 · 通行拱廊']),
    'E3':('东门前广场',967.62,581.53,['东门广场与花坛']),
    'W1':('升旗台与旗杆',533.49,489.27,['升旗台与旗杆']),
    'N1':('图书馆前圆池',726.9,445.8,['图书馆前 · 红石圆池']),
    'N2':('图书馆东侧廊架与小门',785.74,411.29,['图书馆东侧 · 弧形廊架与木凳','图书馆东侧 · 白墙小门']),
    'N3':('西侧景石',702,453,['图书馆西侧 · 景石与花坛']),
    'N4':('北院水池与平桥',810,433.55,['北院 · 园池与叠石','北院 · 平桥与木廊架']),
    'N5':('北院临水长廊',847.18,415.54,['北院 · 临水长廊']),
    'N6':('北院东廊与水榭',864.66,434.32,['北院 · 东廊','北院 · 水榭']),
    'N7':('北院飞檐亭',857.48,455.96,['北院 · 飞檐亭']),
    'N8':('北院假山旁六角亭',785.03,442.4,['北院 · 池西小亭']),
    'N9':('北院假山洞',777.8,442.4,['北院 · 假山洞']),
    'N10':('A 楼北庭重檐亭与游廊',774.38,544.24,[]),
    'N11':('北拱门主路北列高树与树池',767.5,479.93,[]),
    'N12':('北拱门主路南列高树与树池',767.5,499.29,[]),
    'S1':('南院圆形广场',760.58,735.12,['南院 · 圆形广场与弧形柱廊']),
    'S2':('南院石柱与浮雕',734.15,631.94,['南院 · 石柱与浮雕']),
    'S3':('南院红柱方亭',780.3,708,['南院 · 读书亭']),
    'S4':('南院石廊',728.67,777.88,['南院 · 石廊与小顶亭']),
    'S5':('南院小径旁长廊',849,615.76,['南院 · 小径旁的廊子']),
    'S6':('南池与白石拱桥',747.8,693.2,['池边石刻 · 上善若水','南院 · 白石拱桥']),
    'S7':('南池叠石与三级跌水',766.72,692.37,['南院 · 叠石假山','南院 · 三级跌水']),
    'W2':('西北院红褐色棚顶',227.97,188.1,[]),
    'N13':('图书馆北侧长棚',724.175,335.5,[]),
    'N14':('实验楼北侧长棚',865.87,347.99,[]),
    'S8':('B 区楼后浅色棚',850.39,783.54,[]),
}
ALIASES={name:key for key,(_,_,_,names) in FEATURES.items() for name in names}
ALIASES['食堂背后长棚']='16'

def structure(anchors):
    d={f'{i:02d}':(name,x/S+580,y/S+490) for i,name,x,y in anchors}
    d.update({key:(name,u,v) for key,(name,u,v,_) in FEATURES.items()})
    return d

def blank(anchors):
    return {'单位':'相对本次影像校准模型的总改动，依次为向东米数、向北米数、顺时针角度。负数表示反方向。归零即复原。',
            '位置':{key+' '+name:[0,0,0] for key,(name,_,_) in structure(anchors).items()}}

def read_changes(path,defs):
    obj=json.loads(path.read_text(encoding='utf-8-sig'))
    changes={}
    for field,d in obj['位置'].items():
        code=field.split(' ',1)[0]
        if code in changes or code not in defs:raise ValueError('校正编号重复或无效 '+field)
        if not isinstance(d,list) or len(d)!=3 or not all(type(v) in (int,float) and isfinite(v) for v in d):
            raise ValueError('请按 [向东米数,向北米数,顺时针角度] 填写 '+field)
        changes[code]=d
    return changes

def identify(name,key,x,y,defs):
    if name in ALIASES:return ALIASES[name]
    if name in defs:return name
    if len(name)>=3 and name[:2].isdigit() and name[2]==' ':
        code=name[:2]
        if code not in defs:raise ValueError(name)
        return code
    # Fixtures and ground cover attached to the court walk. Only instances
    # within the walk move with 33. Other lights, bins and benches stay put.
    if not name and 618.1<(x/S+580)<660 and 493<(y/S+490)<661.98:
        if key in {'草坪灯 · 圆帽','双臂路灯','木座椅','分类垃圾桶','post','wall'} or key.startswith('草坪簇'):
            return '33'
    return None

def apply_xy(spec,x,y):
    du,dn,angle=spec['delta']
    u,v=spec['pivot']
    cx,cy=(u-580)*S,(v-490)*S
    c,s=cos(radians(angle)),sin(radians(angle))
    return cx+(x-cx)*c-(y-cy)*s+du, cy+(x-cx)*s+(y-cy)*c-dn

def uv(spec,u,v):
    if not any(spec['delta']):return u,v
    x,y=apply_xy(spec,(u-580)*S,(v-490)*S)
    return x/S+580,y/S+490

def adjust(out,owners):
    defs=structure(out['ids'])
    path=Path(os.environ.get('CAMPUS_LAYOUT',SOURCE))
    values=read_changes(path,defs)
    layout={code:dict(name=name,pivot=[u,v],delta=values.get(code,[0,0,0]),sites=[],walls=[],floor=[])
            for code,(name,u,v) in defs.items()}
    for part in ['sites','walls','floor']:
        if len(owners[part])!=len(out[part]):raise ValueError(part)
        for i,(item,name) in enumerate(zip(out[part],owners[part])):
            site=part=='sites'
            j=int(site);x,y=item[j:j+2]
            kind=item[0] if site else (item[6] if part=='walls' else '')
            code=identify(name,kind,x,y,defs)
            if not code:continue
            spec=layout[code];spec[part].append(i)
            if not any(spec['delta']):continue
            item[j:j+2]=apply_xy(spec,x,y)
            a=radians(spec['delta'][2])
            if site:item[4]+=a
            else:
                c,s=item[4:6]
                item[4:6]=[cos(a)*c-sin(a)*s,sin(a)*c+cos(a)*s]
    for record in out['ids']:
        spec=layout[f'{record[0]:02d}']
        if any(spec['delta']):record[2:4]=apply_xy(spec,*record[2:4])
    if missing:=[code for code,spec in layout.items() if not spec['sites']]:
        raise ValueError('未绑定建筑或景观 '+str(missing))
    out['layout']=layout
    print('Layout',len(layout),'controls | corrections',','.join(k for k,s in layout.items() if any(s['delta'])) or 'none')
