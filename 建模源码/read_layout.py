"""从在 Blender 中手动移动过的校正物体提取平移和朝向。只读源工程。"""
import bpy,os,json,sys
from pathlib import Path
from math import degrees
from mathutils import Vector
if not bpy.app.background:raise RuntimeError('后台调用此脚本')
table=json.loads(Path(__file__).with_name('位置校正.json').read_text(encoding='utf-8-sig'))
names={k.split()[0]:k for k in table['位置']}
values={}
for ob in bpy.context.scene.objects:
    if not (ob.type=='EMPTY' and '校正编号' in ob):continue
    code=ob['校正编号']
    if code not in names or names[code] in values:raise ValueError('未知或重复编号 '+code)
    pos,rotation,scale=ob.matrix_world.decompose()
    angle=rotation.to_euler('XYZ')
    if max(abs(pos.z),abs(angle.x),abs(angle.y),(scale-Vector((1,1,1))).length)>1e-4:
        raise ValueError('校正物体只支持水平移动和绕竖轴转动 '+code)
    values[names[code]]=[round(pos.x-ob['原点东米'],4),round(pos.y-ob['原点北米'],4),round(-degrees(angle.z),4)]
# Older versions may predate independent garden and canopy controls.
for code in ('N8','N9','N10','N11','N12','S6','S7','W2','N13','N14','S8'):
    if names.get(code) not in values:values[names[code]]=table['位置'][names[code]]
if set(names.values())!=set(values):raise ValueError('工程不含本版完整的位置控制物体')
table['位置']={k:values[k] for k in table['位置']}
dest=Path(os.environ['CAMPUS_LAYOUT'])
with dest.open('x',encoding='utf8') as f:json.dump(table,f,ensure_ascii=False,indent=2)
print('校正位置',len(values),'处，其中变动',sum(any(a) for a in values.values()),'处',flush=True)
