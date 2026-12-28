# Copyright 2026 WorldArena Team (Tsinghua University & Collaborators)
# SPDX-License-Identifier: Apache-2.0
"""Check WorldArena paths with Hydra only, without starting simulators or workers."""

import json
import os
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from hydra import compose, initialize_config_dir

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "examples" / "embodiment" / "config"


class TestWorldModelPaths(TestCase):
    """Check configuration paths after moving the RLinf module."""

    def test_robotwin_paths(self) -> None:
        """Resolve both tasks, the HTTP server, and local asset overrides."""
        env = {
            "REPO_PATH": str(ROOT),
            "EMBODIED_PATH": str(CONFIG.parent),
            "ROBOTWIN_PATH": str(ROOT / "RoboTwin"),
            "WAN_ROBOTWIN_ADJUST_BOTTLE_CKPT": str(ROOT / "bottle model"),
            "WAN_ROBOTWIN_CLICK_BELL_CKPT": str(ROOT / "bell model"),
            "OPENPI_CKPT_PATH": str(ROOT / "policy checkpoint"),
        }
        with (
            patch.dict(os.environ, env),
            initialize_config_dir(config_dir=str(CONFIG), version_base="1.1"),
        ):
            os.environ.pop("ROBOTWIN_ASSETS_PATH", None)
            for task in ("adjust_bottle", "adjust_bottle_http", "click_bell"):
                cfg = compose(config_name=f"wan_robotwin_{task}_grpo_openpi_pi05")
                self.assertTrue(Path(cfg.env.eval.seeds_path).is_file())
                self.assertEqual(
                    Path(cfg.env.eval.assets_path), ROOT / "RoboTwin/assets"
                )
                self.assertEqual(cfg.actor.model.model_path, env["OPENPI_CKPT_PATH"])
                name = "bell model" if task == "click_bell" else "bottle model"
                self.assertEqual(Path(cfg.env.train.model_path).parent, ROOT / name)
                os.environ["ROBOTWIN_ASSETS_PATH"] = str(ROOT / "external assets")
                self.assertEqual(
                    Path(cfg.env.eval.assets_path), ROOT / "external assets"
                )
                del os.environ["ROBOTWIN_ASSETS_PATH"]
            server = compose(config_name="env/wan_robotwin_adjust_bottle_http")
            self.assertEqual(Path(server.env.model_path).parent, ROOT / "bottle model")

    def test_local_checkpoint_defaults(self) -> None:
        """Look up default weights under the relocated module, without any downloads."""
        env = {"REPO_PATH": str(ROOT), "EMBODIED_PATH": str(CONFIG.parent)}
        with (
            patch.dict(os.environ, env, clear=True),
            initialize_config_dir(config_dir=str(CONFIG), version_base="1.1"),
        ):
            server = compose(config_name="env/wan_robotwin_adjust_bottle_http")
            models = ROOT / "checkpoints"
            self.assertEqual(
                Path(server.env.wan_wm_hf_ckpt_path),
                models / "RLinf-Wan-RobotWin-AdjustBottle",
            )
            self.assertEqual(
                Path(server.env.reward_model.from_pretrained),
                models / "robotwin_reward_model.pth",
            )
            self.assertEqual(
                Path(server.env.reward_model.t5_model_name), models / "t5-base"
            )
            for config in sorted(CONFIG.glob("*_libero_*_grpo_openvlaoft.yaml")):
                if config.name.startswith(("wan_", "opensora_")):
                    cfg = compose(config_name=config.stem)
                    self.assertEqual(Path(cfg.actor.model.model_path).parent, models)

    def test_bundled_robotwin_seeds(self) -> None:
        """Check that every local RoboTwin environment has matching seed data."""
        env = {"REPO_PATH": str(ROOT), "EMBODIED_PATH": str(CONFIG.parent)}
        with (
            patch.dict(os.environ, env, clear=True),
            initialize_config_dir(config_dir=str(CONFIG), version_base="1.1"),
        ):
            for path in sorted((CONFIG / "env").glob("robotwin_*.yaml")):
                name = path.stem.removeprefix("robotwin_")
                cfg = compose(config_name=f"env/{path.stem}").env
                seed_file = Path(cfg.seeds_path)
                self.assertIn(name, json.loads(seed_file.read_text()))
                self.assertIn(
                    name, json.loads((seed_file.parent / "eval_seeds.json").read_text())
                )
