"""在全新的目录离线重建。原工程、网页和作者校正表始终按只读方式使用。"""
import argparse,base64,json,os,shutil,subprocess,sys
from datetime import datetime
from pathlib import Path

HERE=Path(__file__).resolve().parent
MASTER=HERE.parent/'海棠花开.html'
RAW={'sky.hdr'} | {
    name+suffix
    for name in ['grass_path_2','asphalt_02','rock_boulder_dry','grey_plaster','rock_face_03','bark_brown_01']
    for suffix in ['.jpg','_n.jpg']
}
def blender_exe():
    candidates=[os.environ.get('BLENDER_EXE'),shutil.which('blender'),
                'E:/SteamLibrary/steamapps/common/Blender/blender.exe']
    for root in ('C:/Program Files/Blender Foundation','C:/Program Files (x86)/Steam/steamapps/common'):
        candidates.extend(sorted(Path(root).glob('Blender*/blender.exe'),reverse=True))
    return next((str(item) for item in candidates if item and Path(item).is_file()),None)
def section(html,first,last):
    a=html.index(first)+len(first)
    return html[a:html.index(last,a)]
def recover(html_path,target,quick):
    # Local assets are in the HTML so the scene can be rebuilt with no
    # dependency download, package installation or credentials.
    vendor=target/'vendor';vendor.mkdir()
    out_tex=target/'tex';out_tex.mkdir()
    doc=html_path.read_text(encoding='utf8')
    for name,file in [('three','three.cjs'),('hdr','HDRLoader.js'),('license','LICENSE.js')]:
        block=section(doc,'/*vendor:'+name+'*/\n','\n/*end:'+name+'*/')
        (vendor/file).write_text(block,encoding='utf8',newline='\n')
    pictures=json.loads(section(doc,'<script id="textures" type="application/json">','</script>'))
    if RAW-pictures.keys():raise ValueError('母版缺少资源 '+str(RAW-pictures.keys()))
    for key in sorted(pictures if quick else RAW):
        if key in ('groundao.png','plan.png') or key.startswith('text'):continue
        if Path(key).name!=key or ':' in key or Path(key).suffix not in ('.jpg','.png','.hdr'):
            raise ValueError(key)
        (out_tex/key).write_bytes(base64.b64decode(pictures[key],validate=True))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--base',default=MASTER,type=Path,help='带内嵌资源的本地漫游母版')
    ap.add_argument('--out',type=Path,help='新建的输出目录')
    ap.add_argument('--blender',default=blender_exe(),help='Blender 可执行文件')
    ap.add_argument('--reuse-surfaces',action='store_true',help='只调整布局时可复用网页中的表面纹理')
    opts=ap.add_mutually_exclusive_group()
    opts.add_argument('--from-blend',type=Path,help='读取此工程中 00 位置校正 下的手工调整，仅限平移和朝向')
    opts.add_argument('--layout',type=Path,help='另选一份位置校正表。未提供时使用源码目录中的表格')
    a=ap.parse_args()
    if not a.blender:ap.error('请用 --blender 指定本机 Blender 路径')
    import numpy,PIL
    if not a.base.is_file():ap.error('未找到含有贴图的母版 HTML')
    if a.from_blend and not a.from_blend.is_file():ap.error('未找到需要读取位置的 Blender 文件')
    target=(a.out or HERE/'build'/datetime.now().strftime('%Y%m%d-%H%M%S-%f')).resolve()
    if target.exists():ap.error('为保留已有成果，--out 请指向新目录')
    target.mkdir(parents=True)
    print('输出目录',target,flush=True)
    env=os.environ.copy()
    layout=(a.layout or HERE/'位置校正.json').resolve()
    if a.from_blend:layout=target/'从工程读取的位置.json'
    env.update(CAMPUS_BUILD=str(target),CAMPUS_LAYOUT=str(layout),PYTHONUTF8='1',
               PYTHONDONTWRITEBYTECODE='1',PYTHONPATH=str(HERE))
    def run(cmd):
        print('正在生成',Path(cmd[cmd.index('--python')+1] if '--python' in cmd else cmd[2]).name,flush=True)
        subprocess.run(list(map(str,cmd)),cwd=str(target),env=env,check=True)
    def blender(script,extra=()):
        run([a.blender,'--background','--factory-startup','--disable-autoexec',
             '--python-exit-code','1',*extra,'--python',HERE/script])
    def python(script,*extra):
        run([sys.executable,'-B',HERE/script,*extra])
    recover(a.base.resolve(),target,a.reuse_surfaces)
    if a.from_blend:blender('read_layout.py',[a.from_blend.resolve()])
    if not layout.is_file():raise FileNotFoundError(layout)
    blender('inscriptions.py')
    python('campus.py',*(() if a.reuse_surfaces else ('--textures',)))
    python('shade.py')
    python('build_html.py')
    blender('blender_scene.py')
    if not all((target/('海棠花开.'+s)).stat().st_size>1_000_000 for s in ('html','blend')):
        raise ValueError('输出缺失')
    print('已生成 Blender 和 HTML 文件，原文件保持不动。',target)
if __name__=='__main__':main()
