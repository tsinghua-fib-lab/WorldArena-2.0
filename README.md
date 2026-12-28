<div align="center">

# 🌍 WorldArena 2.0

### Extending Embodied World Model Benchmarking on Modality, Functionality, and Platform

**ICLR 2027**

<p>
  <a href="https://world-arena.ai/"><img src="https://img.shields.io/badge/Website-WorldArena%202.0-0d9488?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Website"></a>
  <a href="https://arxiv.org/abs/2605.17912v2"><img src="https://img.shields.io/badge/arXiv-2605.17912-b31b1b?style=for-the-badge&logo=arxiv&logoColor=white" alt="arXiv"></a>
  <a href="https://huggingface.co/spaces/WorldArena/WorldArena2.0"><img src="https://img.shields.io/badge/Leaderboard-HuggingFace-f59e0b?style=for-the-badge&logo=huggingface&logoColor=white" alt="Leaderboard"></a>
  <a href="https://huggingface.co/datasets/WorldArena/WorldArena2.0"><img src="https://img.shields.io/badge/Dataset-HuggingFace-2563eb?style=for-the-badge&logo=huggingface&logoColor=white" alt="Dataset"></a>
</p>

<p>
  <a href="assets/WeChat.png"><b>WeChat Group</b></a> &nbsp;·&nbsp;
  <a href="mailto:worldarenav2@outlook.com?subject=WorldArena%20Discord%20invite"><b>Request a Discord invite</b></a> &nbsp;·&nbsp;
  <a href="http://iros2026challenge.world-arena.ai/"><b>Challenge</b></a> &nbsp;·&nbsp;
  <a href="#-quick-start"><b>Quick Start</b></a> &nbsp;·&nbsp;
  <a href="#-citation"><b>Citation</b></a>
</p>

<p>
  <strong>Zhuohang&nbsp;Li</strong><sup>1,*</sup>,
  <strong>Yiding&nbsp;Ma</strong><sup>1,*</sup>,
  <strong>Yu&nbsp;Shang</strong><sup>1,*,†</sup>,
  <strong>Lei&nbsp;Jin</strong><sup>1,*</sup>,
  <strong>Shengyuan&nbsp;Wang</strong><sup>1,*</sup>,
  Jianjie&nbsp;Fang<sup>1</sup>,
  Zhaolu&nbsp;Wang<sup>5</sup>,<br/>
  Xvyuan&nbsp;Liu<sup>1</sup>,
  Yinzhou&nbsp;Tang<sup>1</sup>,
  Xin&nbsp;Jin<sup>1</sup>,
  Ziyou&nbsp;Wang<sup>1</sup>,
  Weikang&nbsp;Su<sup>1</sup>,
  Xin&nbsp;Zhang<sup>1</sup>,
  Haisheng&nbsp;Su<sup>2</sup>,
  Weizhen&nbsp;He<sup>1</sup>,<br/>
  Wei&nbsp;Wu<sup>1</sup>,
  Haoyi&nbsp;Duan<sup>3</sup>,
  Gordon&nbsp;Wetzstein<sup>3</sup>,
  Xihui&nbsp;Liu<sup>6</sup>,
  Dhruv&nbsp;Shah<sup>4</sup>,
  Zhaoxiang&nbsp;Zhang<sup>8</sup>,
  Zhibo&nbsp;Chen<sup>9</sup>,<br/>
  Jun&nbsp;Zhu<sup>1</sup>,
  Yonghong&nbsp;Tian<sup>7</sup>,
  Tat-Seng&nbsp;Chua<sup>10</sup>,
  Xin&nbsp;Wang<sup>1</sup>,
  Wenwu&nbsp;Zhu<sup>1</sup>,
  <strong>Chen&nbsp;Gao</strong><sup>1,‡</sup>,
  <strong>Yong&nbsp;Li</strong><sup>1,‡</sup>
</p>

<sub>* Equal contribution &nbsp;&nbsp; † Project leader &nbsp;&nbsp; ‡ Corresponding author</sub>

<p>
  <a href="assets/WorldArena2.png"><img src="assets/WorldArena2.png" alt="WorldArena 2.0 extends WorldArena to visuotactile world models, interactive RL environments, and real robots." width="94%"/></a>
</p>

</div>

<details>
<summary><strong>Author affiliations</strong></summary>

<p align="center">
  <sup>1</sup>Tsinghua University &nbsp;·&nbsp; <sup>2</sup>Shanghai Jiao Tong University &nbsp;·&nbsp; <sup>3</sup>Stanford University &nbsp;·&nbsp; <sup>4</sup>Princeton University<br/>
  <sup>5</sup>Zhongguancun Academy &nbsp;·&nbsp; <sup>6</sup>The University of Hong Kong &nbsp;·&nbsp; <sup>7</sup>Peking University &nbsp;·&nbsp; <sup>8</sup>Chinese Academy of Sciences<br/>
  <sup>9</sup>University of Science and Technology of China &nbsp;·&nbsp; <sup>10</sup>National University of Singapore
</p>

</details>

<p align="center">
  <a href="https://world-arena.ai/v1/">WorldArena 1.0</a> &nbsp;·&nbsp;
  <a href="https://github.com/tsinghua-fib-lab/WorldArena">1.0 Code</a> &nbsp;·&nbsp;
  <a href="#-core-extensions">2.0 Implementations</a> &nbsp;·&nbsp;
  <a href="#-submission--challenge-guides">Submit Your Model</a>
</p>

## 📢 News & Updates

- **[2026-12]** 🎉 [WorldArena 2.0](https://arxiv.org/abs/2605.17912v2) was accepted to **ICLR 2027**.
- **[2026-07]** We launched the [IROS 2026 WorldArena 2.0 Challenge](http://iros2026challenge.world-arena.ai/).
- **[2026-05]** 🚀 We open-sourced **WorldArena 2.0**.

---

## 📑 Table of Contents

[Overview](#-overview) · [Datasets](#-datasets) · [Repository](#-repository-architecture) · [Quick Start](#-quick-start) · [Core Extensions](#-core-extensions) · [Leaderboard](#-live-leaderboard) · [Submission](#-submission--challenge-guides) · [Community](#-community--acknowledgement) · [Citation](#-citation)

---

## 🔍 Overview

| **Visuotactile prediction** | **Interactive RL** | **Real-robot evaluation** |
| :---: | :---: | :---: |
| <img src="assets/demos/tactile.gif" width="320" alt="Vision and tactile observations during HDMI insertion"/> | <img src="assets/demos/rl.gif" width="320" alt="Simulated robot adjusting a bottle in RoboTwin 2.0"/> | <img src="assets/demos/robot.gif" width="320" alt="A physical robot pouring water into a cup"/> |
| [Insert HDMI · UniVTAC](visual-tactile_world_model_pipeline/README.md) | [Adjust Bottle · RoboTwin 2.0](RL_env_benchmark/README.md) | [Pour Water · Real robot](real_world_benchmark/README.md) |

<sub>Task demonstrations are sped up for display. [Watch the full clips on the project website](https://world-arena.ai/).</sub>

**WorldArena 2.0** evaluates how a world model predicts contact, supports policy learning, and guides a physical robot. It extends [WorldArena 1.0](https://github.com/tsinghua-fib-lab/WorldArena) along three axes.

| Axis | From (WorldArena 1.0) | To (WorldArena 2.0) | Key Benchmark Scope |
| :--- | :--- | :--- | :--- |
| **✋ Modality** | Vision-only prediction | **Visuotactile modeling & control** | Vision and touch on UniVTAC |
| **🌍 Functionality** | Offline data engine, planning & policy eval | **Interactive RL environments** | Policy training in world models and evaluation in RoboTwin 2.0 |
| **🤖 Platform** | Single-simulator evaluation | **Cross-embodiment sim-to-real** | RoboTwin 2.0, LIBERO, and AgileX Split-Type ALOHA |

---

## 📦 Datasets

| Dataset | Contents | Get started |
| :--- | :--- | :--- |
| [WorldArena 2.0 · Piper](https://huggingface.co/datasets/WorldArena/WorldArena2.0) | Real-robot demonstrations with vision-only and visuotactile tasks | [Task descriptions](assets/track3_description.md) |
| [WorldArena 2.0 · Franka](https://huggingface.co/datasets/WorldArena/WorldArena2.0_Franka_FR3) | Single-arm robot demonstrations | [Policy interface](assets/policy_guide.md) |
| [UniVTAC](https://modelscope.cn/datasets/byml2024/UniVTAC) | Multiview images, tactile observations, and actions for the visuotactile pipeline | [Download and train](visual-tactile_world_model_pipeline/README.md) |

## 🧭 Repository Architecture

The four modules have separate environments. Start with the guide for the task you want to run.

| Module | Directory | Description | Docs |
| :--- | :--- | :--- | :--- |
| **Visuotactile Pipeline** | [`visual-tactile_world_model_pipeline/`](visual-tactile_world_model_pipeline/) | Plug-in Tactile VAE, two-stream visuotactile prediction, and action decoding on UniVTAC | [Guide](visual-tactile_world_model_pipeline/README.md) |
| **WM-as-RL Benchmark** | [`RL_env_benchmark/`](RL_env_benchmark/) | RLinf environment adapters, a world model service interface, and GRPO configurations for RoboTwin 2.0 | [Guide](RL_env_benchmark/README.md) |
| **Real-Robot Suite** | [`real_world_benchmark/`](real_world_benchmark/) | Policy worker, example policy, and WebSocket and hub interfaces for remote evaluation | [Guide](real_world_benchmark/README.md) |
| **OOD Video Quality** | [`video_quality_ood/`](video_quality_ood/) | Video evaluation scripts, VLM judges, JEPA similarity, and CSV aggregation | [Guide](video_quality_ood/README.md) |
| **Submission Docs** | [`assets/`](assets/) | Evaluation protocols and service interfaces for the three tracks | [All Guides](#-submission--challenge-guides) |

---

## 🚀 Quick Start

Clone the repository, then follow **one** of the setup guides below from the repository root. Each module uses its own dependencies.

```bash
git clone https://github.com/tsinghua-fib-lab/WorldArena-2.0.git
cd WorldArena-2.0
```

<details>
<summary><b>1. Train a visuotactile world model on UniVTAC</b></summary>

```bash
cd visual-tactile_world_model_pipeline
conda create -n tactile python=3.12.12 -c conda-forge
conda activate tactile
python -m pip install torch==2.9.1 torchvision==0.24.1
python -m pip install -r requirements.txt
```

Follow the [dataset setup guide](visual-tactile_world_model_pipeline/README.md). If your data or weights are stored elsewhere, set `DATA_ROOT` and `CHECKPOINT_DIR` before running the [training script](visual-tactile_world_model_pipeline/train/run_train_tactile_multiview_8gpu.sh).

</details>

<details>
<summary><b>2. Connect an interactive RL environment to RLinf</b></summary>

Use the [integration guide](RL_env_benchmark/README.md) to configure RLinf, RoboTwin 2.0, and the model checkpoint. The [HTTP environment](RL_env_benchmark/examples/embodiment/config/env/wan_robotwin_adjust_bottle_http.yaml) and [GRPO training configuration](RL_env_benchmark/examples/embodiment/config/wan_robotwin_adjust_bottle_http_grpo_openpi_pi05.yaml) pair a Wan service with an Adjust Bottle policy.

```bash
cd RL_env_benchmark
bash examples/embodiment/run_wan_http_server.sh env/wan_robotwin_adjust_bottle_http
```

When the service is ready, start training in a second terminal from the same module directory.

```bash
bash examples/embodiment/run_embodiment.sh wan_robotwin_adjust_bottle_http_grpo_openpi_pi05 ALOHA
```

</details>

<details>
<summary><b>3. Test the real-robot policy interface locally</b></summary>

The template accepts a mock observation and returns a chunk of 20 actions with 14 values each. You can run this check on a CPU without a robot.

```bash
python -m pip install -r real_world_benchmark/requirements-a.txt
python - <<'PY'
import numpy as np
from real_world_benchmark.policy_loader import load_policy

module = load_policy("real_world_benchmark.examples.policy_template.policy")
obs = {"images": {"cam_high": np.zeros((64, 64, 3), dtype=np.uint8)},
       "prompt": "demo", "state": np.zeros(14, dtype=np.float32)}
actions = module.Policy().infer(obs)["actions"]
assert actions.shape == (20, 14)
print(actions.shape)
PY
```

To connect your own policy, see the [English guide](real_world_benchmark/README.md) or [中文指南](real_world_benchmark/README_zh.md).

</details>

<details>
<summary><b>4. Set up video quality evaluation</b></summary>

The [installation guide](video_quality_ood/README.md) covers CUDA, MMCV, and the separate environments for [standard metrics](video_quality_ood/run_evaluation.sh), [VLM judges](video_quality_ood/run_VLM_judge.sh), and [JEPA similarity](video_quality_ood/run_evaluation_JEPA.sh).

</details>

---

## ✨ Core Extensions

## ✋ Visuotactile World Model Evaluation

<div align="center">
  <img src="assets/vtwm_pipeline.png" alt="Visuotactile World Model Pipeline" width="90%"/>
</div>

Please refer to [visual-tactile](visual-tactile_world_model_pipeline/README.md) for implementation.

---

## 🌍 World Model Evaluation as RL Environments

<div align="center">
  <img src="assets/WM4RL.png" alt="World Models as Interactive RL Environments" width="90%"/>
</div>

Please refer to [RL_env](RL_env_benchmark/README.md) for implementation.

---

## 🤖 Cross-Embodiment Sim-to-Real Evaluation

<div align="center">
  <img src="assets/platform.png" alt="Cross-Embodiment Platforms" width="90%"/>
</div>

Please refer to [real_world task](real_world_benchmark/README.md) for implementation.

---

## 🏆 Live Leaderboard

<p align="center">
  <a href="https://huggingface.co/spaces/WorldArena/WorldArena2.0">
    <img src="https://img.shields.io/badge/Explore%20Live%20Leaderboard-WorldArena%202.0-f59e0b?style=for-the-badge&logo=huggingface&logoColor=white" alt="WorldArena 2.0 Leaderboard"/>
  </a>
</p>

---

## 📤 Submission & Challenge Guides

The [submission guides](assets/) describe the evaluation protocol and input format for each track.

- **Overview:** [All-Track Submission Guidance (EN)](assets/all_submission_guidance.md) | [全赛道提交指南 (中文)](assets/all_submission_guidance_cn.md)
- **Track 1 (Video Quality):** Hugging Face Submission Guideline ([EN](assets/TRACK1_HF_SUBMISSION_GUIDELINE_EN.md) / [中文](assets/TRACK1_HF_SUBMISSION_GUIDELINE_CN.md))
- **Track 2 (WM-RL Environment):** Track 2 Evaluation & Submission Protocol ([EN](assets/track2_benchmark_description_en.md) / [中文](assets/track2_benchmark_description_zh.md)) · Service API ([EN](assets/track2_world_model_service_api_en.md) / [中文](assets/track2_world_model_service_api_zh.md)) · [Official Profile](assets/track2_official_profile.json)
- **Track 3 (Real-Robot):** Track 3 Task Description ([EN](assets/track3_description.md) / [中文](assets/track3_description_cn.md)) · Policy Interface Guide ([EN](assets/policy_guide.md) / [中文](assets/policy_guide_cn.md))

---

## 🤝 Community & Acknowledgement

<a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-10b981?style=for-the-badge" alt="MIT License"></a>

- **Project Website:** <https://world-arena.ai/> (v1 Archive: <https://world-arena.ai/v1/>)
- **Contact:** [worldarenav2@outlook.com](mailto:worldarenav2@outlook.com)
- **Community:** [WeChat Group QR](assets/WeChat.png) · [Request a Discord invite by email](mailto:worldarenav2@outlook.com?subject=WorldArena%20Discord%20invite)

We build upon and thank the open-source communities behind [UniVTAC](https://arxiv.org/abs/2602.10093), [RoboTwin 2.0](https://arxiv.org/abs/2506.18088), [LIBERO](https://libero-project.github.io/), [RLinf](https://github.com/RLinf/RLinf), and [WorldArena 1.0](https://github.com/tsinghua-fib-lab/WorldArena).

---

## 📖 Citation

If you use **WorldArena 2.0** in your research, please cite the paper below.

```bibtex
@inproceedings{li2027worldarena2,
  title     = {{WorldArena 2.0}: Extending Embodied World Model Benchmarking on Modality, Functionality and Platform},
  author    = {Li, Zhuohang and Ma, Yiding and Shang, Yu and Jin, Lei and
            Wang, Shengyuan and Fang, Jianjie and Wang, Zhaolu and Liu, Xvyuan and
            Tang, Yinzhou and Jin, Xin and Wang, Ziyou and Su, Weikang and
            Zhang, Xin and Su, Haisheng and He, Weizhen and Wu, Wei and
            Duan, Haoyi and Wetzstein, Gordon and Liu, Xihui and Shah, Dhruv and
            Zhang, Zhaoxiang and Chen, Zhibo and Zhu, Jun and Tian, Yonghong and
            Chua, Tat-Seng and Wang, Xin and Zhu, Wenwu and Gao, Chen and
            Li, Yong},
  booktitle = {The Fifteenth International Conference on Learning Representations},
  year      = {2027},
  url       = {https://arxiv.org/abs/2605.17912v2}
}
```
