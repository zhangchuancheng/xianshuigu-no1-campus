"""Build the shared geometry, then feed the same model to Blender and to the local browser."""
from mesh import *
import sys
import school, athletics, garden, grounds, groves, surfaces, botany
from finishes import signs,smooth_material
def model():
    school.academic()
    school.gate()
    school.housing()
    athletics.sports()
    grounds.grounds()
    garden.garden()
    groves.spring()
if __name__=='__main__':
    if '--textures' in sys.argv:
        surfaces.materials()
        botany.botany()
    model()
    surfaces.lettering()
    for name,m in mats.items():
        if smooth_material(name):m['smooth']=1
    pack()
    need={mat for a in meshes.values() for mat,g in a['geom'].items() if g}
    miss={mats[k]['tex'] for k in need if mats[k]['tex'] and not (TEX/mats[k]['tex']).is_file()}
    if miss:raise FileNotFoundError(miss)
    print('Trees',len(groves.planted),'signs',len(signs),'height zones',len(heights))
    print('Instances by type', {kind:sum(1 for loc in locations if meshes[loc[0]]['detail']==kind) for kind in ('tree','hero','far','grass','bush')})
