import gradio as gr
import trimesh, numpy as np, torch, tempfile, subprocess, sys, pathlib, requests, io
from PIL import Image
from rembg import remove
ROOT=pathlib.Path(__file__).resolve().parent

def generate(photo,url,bg,w,h,d,faces):
    if photo is None:
        r=requests.get(url,timeout=25); r.raise_for_status(); photo=Image.open(io.BytesIO(r.content)).convert('RGB')
    if bg: photo=remove(photo.convert('RGBA'))
    folder=pathlib.Path(tempfile.mkdtemp()); source=folder/'input.png'; photo.save(source)
    subprocess.run([sys.executable,str(ROOT/'TripoSR/run.py'),str(source),'--output-dir',str(folder),'--device','cuda:0' if torch.cuda.is_available() else 'cpu','--no-remove-bg'],cwd=ROOT/'TripoSR',check=True)
    mesh=trimesh.load(folder/'0/mesh.obj',force='mesh')
    if faces and len(mesh.faces)>faces: mesh=mesh.simplify_quadric_decimation(face_count=int(faces))
    # TripoSR exports Y-up; dimensions are width, height, depth in meters.
    mesh.apply_translation(-mesh.bounds[0]); mesh.apply_scale(np.array([w,h,d])/1000/np.maximum(mesh.extents,1e-9))
    paths=[]
    for ext in ['glb','obj','stl','dae']:
        p=folder/f'modelo.{ext}'; out=mesh.copy()
        if ext=='stl': out.apply_scale(1000)
        if ext=='dae':
            import collada
            doc=collada.Collada(); doc.assetInfo.unitname='meter'; doc.assetInfo.unitmeter=1.0; doc.assetInfo.upaxis='Y_UP'
            vs=collada.source.FloatSource('vertices',out.vertices.flatten(),('X','Y','Z')); geo=collada.geometry.Geometry(doc,'mesh','mesh',[vs]); inputs=collada.source.InputList(); inputs.addInput(0,'VERTEX','#vertices'); geo.primitives.append(geo.createTriangleSet(out.faces.flatten(),inputs,'material')); doc.geometries.append(geo); node=collada.scene.Node('modelo',children=[collada.scene.GeometryNode(geo,[])]); scene=collada.scene.Scene('scene',[node]); doc.scenes.append(scene); doc.scene=scene; doc.write(str(p))
        else: out.export(p)
        paths.append(str(p))
    return paths[0],paths
with gr.Blocks(title='MarcenariaPro Image to 3D') as demo:
    gr.Markdown('# MarcenariaPro Image to 3D V1\n[Pesquisar no Google Imagens](https://images.google.com/) · Use imagens autorizadas. As medidas ajustam a malha, não criam peças de fabricação.')
    with gr.Row():
        with gr.Column():
            photo=gr.Image(type='pil',label='Foto'); url=gr.Textbox(label='URL direta da imagem'); bg=gr.Checkbox(value=True,label='Remover fundo'); w=gr.Number(value=800,label='Largura (mm)',minimum=1); h=gr.Number(value=1800,label='Altura (mm)',minimum=1); d=gr.Number(value=450,label='Profundidade (mm)',minimum=1); faces=gr.Number(value=20000,label='Limite de faces (0 = original)',minimum=0); go=gr.Button('Gerar 3D',variant='primary')
        with gr.Column():
            view=gr.Model3D(label='Visualização'); files=gr.File(file_count='multiple',label='Baixar modelos')
    go.click(generate,[photo,url,bg,w,h,d,faces],[view,files])
if __name__=='__main__': demo.queue().launch(share='--share' in sys.argv)
