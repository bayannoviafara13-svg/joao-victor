# MarcenariaPro Image to 3D V1

## GitHub Pages
Envie a pasta image-to-3d inteira para a raiz do repositório existente, sem substituir index.html do Render Studio. Abra o endereço do site seguido de /image-to-3d/.

## Colab
Baixe MarcenariaPro.ipynb, abra colab.research.google.com, faça upload do notebook, selecione GPU e execute todas as células. Abra o link gradio.live mostrado. Sessões gratuitas têm limites e o link é temporário e público.

## Local
Recomendado Linux/WSL2, Python 3.10, Git, PyTorch compatível com CUDA e compilador C++. Execute `bash instalar.sh` e `python app.py`. Abra http://127.0.0.1:7860. CPU pode ser muito lenta. Dependências do TripoSR podem exigir ajustes conforme ambiente; consulte https://github.com/VAST-AI-Research/TripoSR.

## Uso
Pesquise uma imagem, baixe-a ou copie a URL direta, envie ao gerador. Ajuste dimensões e faces. No SketchUp 2023 use Arquivo > Importar > COLLADA (.dae). STL usa milímetros; OBJ não declara unidades; GLB e DAE usam metros. A orientação e escala devem ser verificadas no SketchUp. A exportação DAE é geométrica, sem textura. A malha estimada não é um projeto paramétrico nem plano de corte.

## Estado
Código inicial não validado com GPU ou SketchUp. Instalação baixa pesos e dependências externas. Use imagens autorizadas e não envie imagens confidenciais a servidores públicos.
