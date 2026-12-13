#!/bin/bash
set -e
cd "$(dirname "$0")"
[ -d TripoSR ] || git clone https://github.com/VAST-AI-Research/TripoSR.git
python -m pip install -r TripoSR/requirements.txt
python -m pip install 'gradio>=5,<6' pycollada fast-simplification 'rembg[cpu]' trimesh
