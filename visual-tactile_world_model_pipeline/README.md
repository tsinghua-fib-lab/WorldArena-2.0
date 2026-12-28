# Tactile Multiview Video Generation

This repository provides training and validation code for tactile multiview video generation based on a diffusion transformer backbone with multiview joint attention and tactile intra-attention layers.

## 1. Environment Setup

From the WorldArena repository root, enter this module before following the examples.

```bash
cd visual-tactile_world_model_pipeline
```

### 1.1 Create Python Environment

```bash
conda create -n tactile python=3.12.12 -c conda-forge
conda activate tactile
```

### 1.2 Install PyTorch

```bash
pip install torch==2.9.1 torchvision==0.24.1
```


### 1.3 Install Dependencies

```bash
pip install -r requirements.txt
```

## 2. Dataset Configuration

We use the **UniVTAC** dataset for training and validation. The dataset contains multiview RGB episodes, tactile marker images, actions, joint states, and virtual forces.

**Dataset link:** [https://modelscope.cn/datasets/byml2024/UniVTAC](https://modelscope.cn/datasets/byml2024/UniVTAC)

### Download the dataset

```bash
pip install modelscope
modelscope download --dataset byml2024/UniVTAC --local_dir ./data/UniVTAC
```

The launchers use `data/UniVTAC` by default. For validation, each HDF5 path in [metadata_val.json](metadata_val.json) is relative to `DATA_ROOT`. If the dataset supplies its own `metadata_val.json`, that file takes precedence.

## 3. Training and Validation

We provide example training and validation scripts based on **Wan 2.2 TI2V-5B**. You can download the pretrained weights from [HuggingFace](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) or [ModelScope](https://modelscope.cn/models/Wan-AI/Wan2.2-TI2V-5B).

Run the launchers in your activated environment. They resolve relative paths from this module, even when called from another directory. Override these defaults with environment variables as needed.

```bash
export CHECKPOINT_DIR=checkpoints/Wan2.2-TI2V-5B
export DATA_ROOT=data/UniVTAC
```

The data and model weights are separate downloads. Training writes to `outputs/stage1` and `outputs/stage2`. Validation writes to `results/stage1` and `results/stage2`. Set `OUTPUT_DIR` for an individual run to choose a different location.

### 3.1 Training

**Eight-GPU training (from base pretrained weights):**
```bash
bash train/run_train_tactile_multiview_8gpu.sh
```

**Stage-2 training with action expert (eight GPUs):**

Point `PRETRAINED_CHECKPOINT_PATH` at a saved stage-1 checkpoint (`outputs/stage1/ckpt_step_*.pt`). The default is `checkpoints/stage1.pt` if you place a copy or symlink there.

```bash
bash train/run_train_tactile_multiview_stage2_8gpu.sh
```

Key configurable flags inside the scripts:
- `--tactile_dim_ratio`: shrink tactile self-attention inner dimension (default 0.25)
- `--joint_dim_ratio`: shrink multiview joint-attention inner dimension (default 0.5)
- `--enable_action_expert`: enable the action-expert branch and freeze the diffusion backbone
- `--use_deepspeed --deepspeed_config train/deepspeed_zero2.json`: enable DeepSpeed

### 3.2 Validation

Set `MODEL_CKPT_PATH` to the checkpoint you want to evaluate. The standard and action-head launchers default to `checkpoints/stage1.pt` and `checkpoints/stage2.pt`, respectively.

**Standard single-GPU validation:**
```bash
bash train/val_tactile_multiview.sh
```

**Action-expert head validation (single GPU):**
```bash
bash train/val_tactile_multiview_head.sh
```

## 4. Evaluation Metrics

Pass the validation output folder directly to `--dataroot`. If you set `OUTPUT_DIR`, use that directory in the corresponding command. The original paired subdirectory layouts (`generate_videos/` and `gt_videos/`, or `pred_actions/` and `gt_actions/`) are also supported.

- **Visual validation (PSNR / SSIM):**

  ```bash
  python metric/val_psnr_ssim.py --dataroot results/stage1 --output_json results/stage1/results.json
  ```

  Computes PSNR and SSIM between generated videos and ground-truth videos.

- **Action offline reference validation (MSE / NATSR):**

  ```bash
  python metric/eval_action_offline.py --dataroot results/stage2 --output_json results/stage2/action_metrics.json --natsr_threshold 0.1
  ```

  Evaluates end-effector action prediction accuracy using Mean Squared Error (MSE) and Normalized Action Success Rate (NATSR).

Please refer to the individual scripts for additional command-line options.
