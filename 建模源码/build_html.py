"""Pack the local walk into a single double-clickable HTML document. No server or network."""
import base64,json,zlib,re,os
from pathlib import Path
ROOT=Path(__file__).resolve().parent
BUILD=Path(os.environ.get("CAMPUS_BUILD",ROOT/'build')).resolve()
THREE=BUILD/'node_modules/three'
def read(p):return p.read_text(encoding='utf8')
def enc(t):return base64.b64encode(t).decode('ascii')
def asset(p):return enc(p.read_bytes())
def make():
    mesh=read(BUILD/'campus.json')
    d=json.loads(mesh)
    tex={'sky.hdr'}
    for rec in d['meshes'].values():
        for m in rec['b']:
            desc=d['mat'][m]
            name=desc['tex']
            if not name:continue
            tex.add(name)
            if desc['n']:
                nn=name.rsplit('.',1)[0]+'_n.jpg'
                if (BUILD/'tex'/nn).is_file():tex.add(nn)
    if (BUILD/'tex'/'groundao.png').is_file():tex.add('groundao.png')
    files={k:asset(BUILD/'tex'/k) for k in sorted(tex)}
    geometry=enc(zlib.compress((BUILD/'campus.bin').read_bytes(),level=4))
    data=json.dumps(files,ensure_ascii=False,separators=(',',':'))
    html=read(ROOT/'viewer.html')
    vendor=BUILD/'vendor'
    if (vendor/'three.cjs').exists():
        code=read(vendor/'three.cjs')
        loader=read(vendor/'HDRLoader.js')
        license=read(vendor/'LICENSE.js')
    else:
        code=read(THREE/'build/three.cjs')
        loader=read(THREE/'examples/jsm/loaders/HDRLoader.js')
        loader=loader.replace('import {','const {',1).replace("} from 'three';",'} = T;').replace('export { HDRLoader };','')
        license='/*\n'+read(THREE/'LICENSE')+'\n*/'
    plate='\n'.join(read(ROOT/'校图'/(p+'.js')) for p in ('base','ground','garden','fields','architecture','labels','title'))
    js='\n'.join(read(ROOT/p) for p in ['engine.js','water.js','windows.js','walk.js'])
    js+='\nfunction drawDiagram(){\n'+plate+'\n}\n'+read(ROOT/'page.js')
    html=html.replace('/*LICENSE*/',license)
    html=html.replace('/*LIBRARY*/',code).replace('/*HDR*/',loader).replace('/*APP*/',js)
    html=html.replace('/*DATA*/',mesh).replace('/*BINARY*/',geometry).replace('/*ASSETS*/',data)
    out=BUILD/'海棠花开.html'
    out.write_text(html,encoding='utf8')
    print(f'{len(tex)} textures, {len(geometry)/1048576:.2f} MiB embedded geometry, {out.stat().st_size/1048576:.2f} MiB total')
if __name__=='__main__':make()
