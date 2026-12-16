---
name: motionclone
description: MotionClone (LPengYang/MotionClone, alias Bujiazi/MotionClone) — ICLR 2025 training-free motion cloning framework for controllable text-to-video, image-to-video, and sketch-to-video generation using sparse temporal attention guidance.
---

# MotionClone (`LPengYang/MotionClone` / alias `Bujiazi/MotionClone`)

Upstream repository: `https://github.com/LPengYang/MotionClone` (`Bujiazi/MotionClone` redirects to the same repository; Pengyang Ling and Jiazi Bu are co-first authors).
Paper: `https://arxiv.org/abs/2406.05338`

## When to Use This Skill
- Extracting camera movement or object motion from a reference video without training/fine-tuning or slow DDIM video inversion, and transferring that motion onto a new prompt (Text-to-Video), reference image (Image-to-Video), or sketch (Sketch-to-Video).
- Requires a local CUDA GPU environment (Python 3.11.3 recommended) with pretrained checkpoints downloaded locally.

## Prerequisites & Pretrained Checkpoints
1. Create environment from upstream `environment.yaml` (full clone needed for full pipeline weights):
   ```bash
   git clone https://github.com/LPengYang/MotionClone.git
   cd MotionClone
   conda env create -f environment.yaml
   conda activate motionclone
   ```
2. Place required checkpoints under `models/`:
   - `models/StableDiffusion/`: `runwayml/stable-diffusion-v1-5`
   - `models/DreamBooth_LoRA/`: community `.safetensors` (e.g., RealisticVision V5.1)
   - `models/Motion_Module/`: AnimateDiff `v3_sd15_adapter.ckpt` and `v3_sd15_mm.ckpt`
   - `models/SparseCtrl/`: `v3_sd15_sparsectrl_rgb.ckpt` and `v3_sd15_sparsectrl_scribble.ckpt` (for I2V / Sketch-to-Video)

## Inference Commands (from `README.md` and `configs/`)
```bash
# Text-to-video with cloned camera motion
python t2v_video_sample.py --inference_config "configs/t2v_camera.yaml" --examples "configs/t2v_camera.jsonl"

# Text-to-video with cloned object motion
python t2v_video_sample.py --inference_config "configs/t2v_object.yaml" --examples "configs/t2v_object.jsonl"

# Image-to-video with motion cloning
python i2v_video_sample.py --inference_config "configs/i2v_rgb.yaml" --examples "configs/i2v_rgb.jsonl"

# Sketch-to-video with motion cloning
python i2v_video_sample.py --inference_config "configs/i2v_sketch.yaml" --examples "configs/i2v_sketch.jsonl"
```

Local reference configs and scripts included in this folder: `configs/`, `t2v_video_sample.py`, `i2v_video_sample.py`, `README.md`.
