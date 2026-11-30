from pathlib import Path
import struct
import numpy as np
from PIL import Image
from manifold3d import Manifold as M, CrossSection as CS, Error

OUTPUT = Path(__file__).parent
Z_BAIAS = (5.0, 30.8, 56.6)
FOLGA = 0.35
LARGURA_MODULO = 70.0
ALTURA_MODULO = 21.0

def caixa(x0,y0,z0,x1,y1,z1):
    return M.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0))

def prisma_frontal(pontos,frente,fundo):
    return CS([np.asarray(pontos,dtype=float)]).extrude(fundo-frente).rotate((90,0,0)).translate((0,fundo,0))

def octogono(x0,z0,x1,z1,c):
    return [(x0+c,z0),(x1-c,z0),(x1,z0+c),(x1,z1-c),
            (x1-c,z1),(x0+c,z1),(x0,z1-c),(x0,z0+c)]

def cilindro_frontal(x,z,a,b,raio_tras,raio_frente=None):
    return M.cylinder(b-a,raio_tras,raio_tras if raio_frente is None else raio_frente,96).rotate((90,0,0)).translate((x,b,z))

def criar_pecas():
    rack=prisma_frontal(octogono(-43,1,43,83,4),0,46)
    rack+=prisma_frontal(octogono(-45,0,45,6,2),-2,48)
    for z in Z_BAIAS:
        rack-=caixa(-LARGURA_MODULO/2-FOLGA,-3,z,LARGURA_MODULO/2+FOLGA,40,z+ALTURA_MODULO+2*FOLGA)
        # Lead-in flares 0.6 mm at the front, fading into the nominal bay.
        front=caixa(-35.95,-2.2,z,35.95,-2.15,z+22.1)
        inner=caixa(-35.35,1.8,z,35.35,1.85,z+21.7)
        rack-=M.batch_hull([front,inner])
    # The same superficial vent relief is mirrored in the other sidewall.
    for z in (20,45.8,71.6):
        for offset in (-3.8,0,3.8):
            cut=caixa(41.7,10,-1.15,44.5,34,1.15).rotate((26,0,0)).translate((0,3,z+offset-9))
            rack-=cut
            rack-=cut.mirror((1,0,0))

    module=prisma_frontal(octogono(-35,0,35,21,1.35),-4,39.5)
    module-=cilindro_frontal(15,10.5,-5,0.7,5.35)
    module-=caixa(27.65,-5,7.15,31.35,.7,13.85)
    for i in range(3):
        groove=[(-29+5*i,4),(-26+5*i,4),(-22+5*i,8),(-25+5*i,8)]
        module-=prisma_frontal(groove,-4.2,-3.4)
    # A shallow panel line rather than raised text; all three modules are identical.
    module-=prisma_frontal(octogono(-29,11,-7,16,1),-4.2,-3.45)

    button=cilindro_frontal(15,10.5,-4.18,.35,5.0)
    button+=cilindro_frontal(15,10.5,-6.7,-4.0,7.4,7.4)
    button+=cilindro_frontal(15,10.5,-8.3,-6.65,7.4,6.5)

    clip_profile=[(24.8,3.4),(33.4,3.4),(34.6,4.6),(34.6,16.4),(33.4,17.6),
                  (24.8,17.6),(24.8,14.3),(28.5,14.3),(28.5,6.7),(24.8,6.7)]
    clip=prisma_frontal(clip_profile,-7.6,-4.0)
    clip+=caixa(27.95,-4.1,7.5,31.05,.35,13.5)
    return rack,module,button,clip

def triangles(solid):
    mesh=solid.to_mesh()
    return np.asarray(mesh.vert_properties)[:,:3][np.asarray(mesh.tri_verts)]

def write_stl(path,solid):
    solid=solid.translate((0,0,-solid.bounding_box()[2]))
    data=triangles(solid)
    with path.open('wb') as stream:
        stream.write(b'STACK | geometria CAD | unidades mm'.ljust(80,b' '))
        stream.write(struct.pack('<I',len(data)))
        for tri in data:
            normal=np.cross(tri[1]-tri[0],tri[2]-tri[0])
            length=np.linalg.norm(normal)
            if length:
                normal/=length
            stream.write(struct.pack('<12fH',*normal,*tri.ravel(),0))

def verificar(rack,module,button,clip):
    for name,s in [('rack',rack),('modulo',module),('botao',button),('clipe',clip)]:
        assert s.status()==Error.NoError and s.volume()>0 and len(s.decompose())==1, name
        v=triangles(s)
        assert np.all(np.isfinite(v)),name
    assert (module^button).volume()<1e-5 and (module^clip).volume()<1e-5
    assert (button^clip).volume()<1e-5
    assert (rack-rack.mirror((1,0,0))).volume()<1e-5
    for z in Z_BAIAS:
        for part in (module,button,clip):
            # Check insertion from the opening to the full, nominal seating depth.
            for advance in np.linspace(-42,.5,86):
                assert abs((rack^part.translate((0,advance,z))).volume())<1e-5, (z,advance)
    print('4 sólidos fechados. 3 baias verificadas em 86 posições de inserção por peça.')

def camera(vector):
    forward=np.asarray(vector,dtype=float);forward/=np.linalg.norm(forward)
    right=np.cross((0,0,1),forward)
    if np.linalg.norm(right)<1e-8:right=np.array((1.,0.,0.))
    right/=np.linalg.norm(right)
    up=np.cross(forward,right)
    return np.column_stack((right,up,forward))

def render(where, objects, view, span, size=850):
    basis=camera(view)
    meshes=[(triangles(s),np.array(color,dtype=float),rack) for s,color,rack in objects]
    points=np.concatenate([tr.reshape(-1,3) for tr,_,_ in meshes])@basis
    center=(points[:,:2].min(0)+points[:,:2].max(0))/2
    k=size*.82/span
    img=np.full((size,size,3),(235,238,241),dtype=np.uint8)
    depth=np.full((size,size),-np.inf)
    light=np.array((-.38,-.60,.68))
    light/=np.linalg.norm(light)
    for tri,color,is_rack in meshes:
        face_min_y=tri[:,:,1].min()
        flank=np.max(tri[:,:,0]*view[0])
        cos=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
        norm=np.linalg.norm(cos,axis=1)
        mask=norm>1e-8
        normals=cos[mask]/norm[mask,None]
        raw=tri[mask]
        projected=raw@basis
        projected[:,:,0]=(projected[:,:,0]-center[0])*k+(size-1)/2
        projected[:,:,1]=(center[1]-projected[:,:,1])*k+(size-1)/2
        for t,n,world in zip(projected,normals,raw):
            if np.dot(n,basis[:,2])<=1e-7:continue
            x0=max(0,int(np.floor(t[:,0].min())))
            x1=min(size,int(np.ceil(t[:,0].max()))+1)
            y0=max(0,int(np.floor(t[:,1].min())))
            y1=min(size,int(np.ceil(t[:,1].max()))+1)
            if x1<=x0 or y1<=y0:continue
            y,x=np.ogrid[y0:y1,x0:x1]
            a,b,c=t
            det=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
            if abs(det)<1e-9:continue
            u=((b[1]-c[1])*(x-c[0])+(c[0]-b[0])*(y-c[1]))/det
            v=((c[1]-a[1])*(x-c[0])+(a[0]-c[0])*(y-c[1]))/det
            w=1-u-v
            zz=u*a[2]+v*b[2]+w*c[2]
            cur=depth[y0:y1,x0:x1]
            hit=(u>=-1e-6)&(v>=-1e-6)&(w>=-1e-6)&(zz>cur)
            if not hit.any():continue
            shade=.56+.43*max(0,float(np.dot(n,light)))+.16*max(0,n[2])
            if is_rack and view[1]<-.4 and abs(world[:,0].mean())<36:
                yy=u*world[0,1]+v*world[1,1]+w*world[2,1]
                occlusion=np.clip(1-np.maximum(yy,0)*.012,.48,1)
                img[y0:y1,x0:x1][hit]=np.clip(occlusion[hit,None]*color*shade,0,255).astype('uint8')
            elif view[1]==-1:
                yy=u*world[0,1]+v*world[1,1]+w*world[2,1]
                occlusion=np.clip(1-np.maximum(yy-face_min_y,0)*.065,.52,1)
                img[y0:y1,x0:x1][hit]=np.clip(occlusion[hit,None]*color*shade,0,255).astype('uint8')
            elif is_rack and abs(view[0])==1:
                xx=(u*world[0,0]+v*world[1,0]+w*world[2,0])*view[0]
                occlusion=np.clip(1-np.maximum(flank-2-xx,0)*.30,.49,1)
                img[y0:y1,x0:x1][hit]=np.clip(occlusion[hit,None]*color*shade,0,255).astype('uint8')
            else:
                img[y0:y1,x0:x1][hit]=np.clip(color*shade,0,255).astype('uint8')
            cur[hit]=zz[hit]
    img=Image.fromarray(img)
    if size>=800:
        img=img.resize((768,768),Image.Resampling.LANCZOS)
    img.save(where)

def main():
    rack,module,button,clip=criar_pecas()
    verificar(rack,module,button,clip)
    stl=OUTPUT/'3D';stl.mkdir(exist_ok=True)
    for label,s in [('rack-3-baias',rack.rotate((-90,0,0))),('modulo-servidor',module.rotate((-90,0,0))),('botao-de-estado',button.rotate((90,0,0))),('clipe-de-controle',clip.rotate((90,0,0)))]:
        write_stl(stl/(label+'.stl'),s)
    images=OUTPUT/'Tripo'
    colors={'rack':(124,136,152),'modulo':(145,157,170),'botao':(115,166,185),'clipe':(115,166,185)}
    parts={'rack':rack,'modulo':module,'botao':button,'clipe':clip}
    for label,obj in parts.items():
        directory=images/label;directory.mkdir(parents=True,exist_ok=True)
        bounds=obj.bounding_box()
        span=max(bounds[i+3]-bounds[i] for i in range(3))
        for name,v in [('frente',(0,-1,0)),('esquerda',(-1,0,0)),('costas',(0,1,0)),('direita',(1,0,0))]:
            render(directory/(name+'.png'),[(obj,colors[label],label=='rack')],v,span)
    assembly=[(rack,(88,100,115),True)]
    for z,state,owner in zip(Z_BAIAS,[(238,64,76),(245,161,44),(54,209,113)],[(38,194,230),(250,136,49),(38,194,230)]):
        for part,col in [(module,(107,117,132)),(button,state),(clip,owner)]:
            assembly.append((part.translate((0,.5,z)),col,False))
    render(OUTPUT/'stack-rack-montado.png',assembly,(.63,-1,.47),106,1030)

if __name__=='__main__':
    main()
