## WorldArena Video Quality Evaluation Environment and Usage Guide

Scope: standard metrics, VLM interaction quality/perspectivity/instruction following, JEPA similarity.
Environment split: `WorldArena` (base metrics), `WorldArena_VLM` (VLM evaluation), `WorldArena_JEPA` (JEPA similarity).

### 1. Prerequisites
- OS: Linux, CUDA 12.8 (aligned with torch cu128).
- Python: 3.10.
- GPU: sufficient for SAM/RAFT/CLIP/VLM inference.

### 2. Base Environment `WorldArena`
Used for standard metrics. Run each block from the repository root, regardless of the folder name.
```bash
conda create -y -n WorldArena python=3.10
conda activate WorldArena

pip install -U pip
pip install "setuptools<81" wheel
pip install --no-build-isolation mmcv==2.2.0
pip install -r video_quality_ood/requirements.txt
pip install ipython
pip install ninja
pip install mamba-ssm
pip install transformers==4.51.3
# Optional: pip install jupyter notebook jupyterlab
```

If you still hit install issues from a stale build cache, clear cache and retry:
```bash
pip cache purge
pip install --no-build-isolation mmcv==2.2.0
pip install --no-cache-dir -r video_quality_ood/requirements.txt
```

### 3. VLM Environment `WorldArena_VLM`
Used for Interaction Quality / Perspectivity / Instruction Following.
```bash
conda create -y -n WorldArena_VLM python=3.10
conda activate WorldArena_VLM
# Core GPU stack (cu128 with torch 2.9.1)
pip install torch==2.9.1 torchvision==0.24.1 torchaudio==2.9.1 --index-url https://download.pytorch.org/whl/cu128
# VLM dependencies
pip install -r video_quality_ood/requirements_worldarena_vlm.txt
pip install git+https://github.com/huggingface/transformers.git
```

### 4. JEPA Environment `WorldArena_JEPA`
Used for JEPA similarity.
```bash
conda create -y -n WorldArena_JEPA python=3.10
conda activate WorldArena_JEPA
pip install -r video_quality_ood/requirements_jedi.txt
# Download weights to video_quality_ood/JEDi/pretrained_models/
mkdir -p video_quality_ood/JEDi/pretrained_models
wget -O video_quality_ood/JEDi/pretrained_models/vith16.pth.tar https://dl.fbaipublicfiles.com/jepa/vith16/vith16.pth.tar
wget -O video_quality_ood/JEDi/pretrained_models/ssv2-probe.pth.tar https://dl.fbaipublicfiles.com/jepa/vith16/ssv2-probe.pth.tar
```

### 5. Data and Naming Rules
- Prepare `summary.json`. Relative paths in the JSON start at its parent directory. Absolute paths work too.
```json
[
  {
    "gt_path": "reference/adjust_bottle/test/cam_high/videos/episode40.mp4",
    "image": "reference/adjust_bottle/test/cam_high/images/episode40.png",
    "prompt": [
      "Lift the narrow-necked bottle using the right arm and hold upright"
    ]
  }
]
```
- Standard preprocessing reads the task name from the fifth path component from the end of `gt_path` and the episode ID from the filename. Keep the suffix `<task>/<split>/<camera>/<stream>/<episode>.mp4`.
- Put generated videos directly in `modelname_test/`, named `<task>_<episode>.mp4`. The example above maps to `adjust_bottle_episode40.mp4`.

### 6. External Weights / Paths
In [config/config.yaml](config/config.yaml), paths starting with `./` are relative to `video_quality_ood/`. Set absolute paths for files on a separate volume if needed. Keep `model_name: test`. The standard pipeline reads and writes the directories under `data` in that file.

Download the required model weights separately using the references in the YAML file. The [SEA-RAFT configuration](WorldArena/third_party/SEA-RAFT/config/eval/spring-M.json) is included. For photometric smoothness, its loader expects a PyTorch state dictionary at `ckpt.photometric_smoothness.model`. Renaming a safetensors file to `.pth` does not convert it. For JEPA, use `videojedi==1.1.0` from [requirements_jedi.txt](requirements_jedi.txt), the [local config](JEDi/configs/vith16_ssv2_16x2x3.yaml) and the weights in Section 4.

### 7. Run Evaluation

Run the examples from the repository root. All three launchers resolve input paths from the current directory. In each evaluation environment, set these variables to match your local files. Only JEPA needs `GT_VIDEO_DIR`.

```bash
MODEL_NAME="modelname"
GEN_VIDEO_DIR="modelname_test"
SUMMARY_JSON="summary.json"
GT_VIDEO_DIR="reference_videos"
METRIC_LIST="image_quality,photometric_smoothness"
```

VLM evaluation uses the generated video directory and summary JSON. JEPA requires a matching GT video directory (only .mp4 files following naming rules, no nesting).
- VLM metrics (interaction quality, perspectivity, instruction following) (requires `WorldArena_VLM` env):
```bash
bash video_quality_ood/run_VLM_judge.sh "$MODEL_NAME" "$GEN_VIDEO_DIR" "$SUMMARY_JSON"
```
- JEPA similarity (requires `WorldArena_JEPA` env):
```bash
bash video_quality_ood/run_evaluation_JEPA.sh "$GEN_VIDEO_DIR" "$GT_VIDEO_DIR"
```
The separate action-following protocol uses this layout under `data_action_following/`:
```
data_action_following
  ├── gt_dataset/
  │      ├── {task_name}/
  │      │   ├── episode_{x}/
  │      │   │   ├── prompt/
  │      │   │   │   ├── init_frame.png
  │      │   │   │   └── prompt.txt
  │      │   │   └── video/
  │      │   │       ├── frame_00000.jpg
  │      │   │       ├── ...
  │      │   │       └── frame_0000n.jpg
  │      │   ├── episode_{x+1}/
  │      │   └── ...
  │      ├── {task_name1}/
  │      └── ...
  ├── generated_dataset/
  │      ├── {task_name}/
  │      │   ├── episode_{x}/
  │      │   │   ├── 1/
  │      │   │   │   └── video/
  │      │   │   │       ├── frame_00000.jpg
  │      │   │   │       ├── ...
  │      │   │   │       └── frame_0000n.jpg
  │      │   │   ├── 2/
  │      │   │   └── 3/
  │      │   ├── episode_{x+1}/
  │      │   └── ...
  │      ├── {task_name1}/
  │      └── ...
  │

```
Videos in subfolders 2 and 3 can be created by modifying the original prompt to guide two different actions; you can call an LLM or write manually. 

Use these two prompts to generate two new action videos. If the action-guided video lacks a modifiable prompt, consider using other actions from the same task to achieve different actions.

Name the three directories `modelname_test` `modelname_test_1` `modelname_test_2`:

- Action following requires the separate diversity preprocessing and evaluation scripts. This snapshot includes the naming convention above but does not include `WorldArena/action_following.py`, `preprocess_datasets_diversity.py`, or `run_action_following.sh`. The standard evaluation command below does not run action following.
- Other metrics (requires `WorldArena` env):
```bash
bash video_quality_ood/run_evaluation.sh "$MODEL_NAME" "$GEN_VIDEO_DIR" "$SUMMARY_JSON" "$METRIC_LIST"
```

For `trajectory_accuracy`, the standard launcher expects existing reference tracks under `data/gt_dataset/<task>/<episode>/traj/traj.npy`. For a new dataset, prepare the tracks once before running the standard launcher:

```bash
python video_quality_ood/preprocess_datasets.py --gen_video_dir "$GEN_VIDEO_DIR" --summary_json "$SUMMARY_JSON" --config_path video_quality_ood/config/config.yaml
python video_quality_ood/processing/video_resize.py --config_path video_quality_ood/config/config.yaml
python video_quality_ood/processing/detection_tracking.py --config_path video_quality_ood/config/config.yaml
```

- Metric aggregation (requires `WorldArena` env):
```bash
python video_quality_ood/csv_results/aggregate_results.py --model_name "$MODEL_NAME" --csv_name aggregated_results.csv
```
The default output is `video_quality_ood/csv_results/aggregated_results.csv`.


