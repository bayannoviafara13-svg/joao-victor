# MarcenariaPro AI Render V1
Protótipo de extensão para SketchUp 2023. Captura PNG, prepara prompt e abre ComfyUI local. Não inclui geração automática nem modelos de IA.
## Instalação
No SketchUp, abra Gerenciador de extensões > Instalar extensão e selecione o RBZ incluído. Abra Extensões > MarcenariaPro AI Render.
## Renderização gratuita local
Instale ComfyUI seguindo https://github.com/Comfy-Org/ComfyUI . Inicie o servidor local na porta 8188. Instale um checkpoint compatível com seu hardware e licença. Abra um fluxo image-to-image, carregue a captura PNG, cole o prompt no nó de texto positivo, configure denoise baixo (por exemplo 0.3), execute e salve a imagem. ControlNet é opcional e requer modelos e fluxo compatíveis. A IA pode alterar geometria; não use o render para medidas de fabricação.
## GitHub
Extraia o ZIP e envie os arquivos para um novo repositório. O GitHub hospeda código, não executa o motor local. O RBZ pode ser publicado em Releases.
## Limitações
Não testado em uma instalação real do SketchUp ou ComfyUI. Sem catálogo paramétrico, animações ou integração automática de API nesta versão.
