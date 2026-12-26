"""在 Blender 里把现场可读的字样转成封闭轮廓，供两个场景共用。
只取实际出现的字，不分发字库。在已经准备好提取结果时可跳过此步。
"""
import bpy
from pathlib import Path
import os,json
if not bpy.app.background:raise RuntimeError('请在后台的独立 Blender 进程执行此脚本')
root=Path(__file__).resolve().parent
build=Path(os.environ.get("CAMPUS_BUILD",root/"build")).resolve()
build.mkdir(exist_ok=True,parents=True)
families={
    'calli':('STXINGKA.TTF','天津市咸水沽第一中学周汝昌勿以善小而不为恶之',3),
    'kai':('simkai.ttf','敦品励学砥砺品德勤奋学习图书馆体育馆上善若水厚德载物餐厅艺术厅行政楼思想者悟弘毅知识改变世界阅读人生教楼区ABC',2)
}
# Use local fonts once at build time. The text is approximated from the photographs.
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
table={}
for family,(fn,string,quality) in families.items():
    font=bpy.data.fonts.load(str(Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'/fn))
    curve=bpy.data.curves.new('字模','FONT')
    curve.font=font
    curve.fill_mode='BOTH'
    curve.resolution_u=quality
    curve.extrude=0.
    curve.bevel_depth=0.
    letter=bpy.data.objects.new('字模',curve)
    scene.collection.objects.link(letter)
    for ch in dict.fromkeys(string):
        curve.body=ch
        bpy.context.view_layer.update()
        evaluated=letter.evaluated_get(bpy.context.evaluated_depsgraph_get())
        mesh=evaluated.to_mesh()
        mesh.calc_loop_triangles()
        vertices=[(round(v.co.x,6),round(v.co.y,6)) for v in mesh.vertices]
        unique=list(dict.fromkeys(vertices))
        ids={k:i for i,k in enumerate(unique)}
        faces=[];border={}
        for f in mesh.loop_triangles:
            ia,ib,ic=(ids[vertices[i]] for i in f.vertices)
            a,b,c=unique[ia],unique[ib],unique[ic]
            d=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
            if abs(d)<1.e-11:continue
            if d<0:ib,ic=ic,ib
            faces.append([ia,ib,ic])
            for p,q in [(ia,ib),(ib,ic),(ic,ia)]:
                if (q,p) in border:del border[q,p]
                else:border[p,q]=True
        evaluated.to_mesh_clear()
        if not faces:raise ValueError(f'字形生成失败 {family} {ch}')
        table[family+'-'+ch]=[unique,faces,list(border)]
        print(f'{family} {ch}  {len(unique)} points / {len(faces)} faces / {len(border)} edges')
file=build/'glyphs.json'
file.write_text(json.dumps(table,ensure_ascii=False,separators=(',',':')),encoding='utf8')
print('Generated',len(table),'glyphs',file.stat().st_size)
