**English** | [中文](README_zh.md)

# WorldArena A-Side Policy Worker Example

This branch provides a minimal integration example for the model side (Side A). It implements a `wa-policy-v1` / `wa-hub-v1` policy worker and connects a local `Policy.infer(new_obs)` implementation to WorldArena's scheduling system.

This branch does not include:

- Side C robot implementations or private robot communication packages.
- Side B `benchmark_runner` / Hub server scheduling implementations or task-suite evaluation code.

## Directory Structure

```text
.
├── serve_policy_worldarena.py   # Side A entry point (WebSocket / Hub worker)
├── policy_loader.py             # load_policy: load a Policy by file path or module path
├── worldarena/                  # Protocols, schemas, serialization, legacy bridge, Hub client
│   ├── policy_remote.py         # wa-policy-v1 WebSocket server
│   ├── hub_policy_worker.py     # wa-hub-v1 policy worker loop
│   ├── hub_worker.py            # Hub HTTP long-poll client
│   ├── bridges/legacy_policy.py # ObservationPacket ↔ new_obs / actions ↔ ActionPacket
│   ├── schema.py / protocol.py / serde.py
│   └── hub_json.py / hub_codec.py / hub_protocol.py
├── examples/policy_template/    # Minimal runnable smoke-test Policy (no model weights required)
├── policy/_template/            # Template to copy when implementing a custom Policy
├── docs/
│   ├── policy_a_standard_protocol.md
│   ├── policy_a_standard_protocol_vision_only.md
│   ├── new_policy_integration.md
│   └── wa-hub-v1-api.md
├── scripts/start_policy_ws.sh
├── scripts/start_policy_hub.sh
├── requirements-a.txt
└── pyproject.toml
```

## Installation

Run the following commands from the WorldArena repository root. All subsequent examples use the `real_world_benchmark` directory.

```bash
cd real_world_benchmark
python -m venv .venv
source .venv/bin/activate
pip install -e .
pip install -r requirements-a.txt
```

Optional: If observation packets contain JPEG image fields that need to be decoded locally, install `opencv-python-headless` (already listed in the requirements).

## Implementing the Policy Class

The policy module must provide a class named `Policy`:

```python
from typing import Any, Dict, Optional
import numpy as np

class Policy:
    def __init__(self, config_path: Optional[str] = None):
        ...

    def reset(self, reset_info: Optional[Dict[str, Any]] = None) -> None:
        ...

    def infer(self, new_obs: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "actions": np.zeros((chunk, action_dim), dtype=np.float32),
            "policy_metadata": {
                "policy_id": "MyPolicy",
                "action_format": "joint",  # or eef6d_single / eef6d
                "action_dim": action_dim,
                "chunk_size": chunk,
            },
            "policy_timing": {"infer_ms": 0.0},
        }
```

The framework converts the canonical `ObservationPacket` into `new_obs` through the legacy bridge.  
**Natural-language task instructions come from the Side B task suite.** Side A should read them from either of the following equivalent fields:

- `new_obs["prompt"]`
- `ObservationPacket.context.task_instruction`

See the following examples:

- Runnable smoke-test example: `examples/policy_template/policy.py`
- Custom policy template: `policy/_template/policy.py`

## Starting in WebSocket Mode (wa-policy-v1)

```bash
python -m real_world_benchmark.serve_policy_worldarena \
  real_world_benchmark.examples.policy_template.policy \
  --host 0.0.0.0 \
  --port 8000
```

Alternatively:

```bash
bash scripts/start_policy_ws.sh
```

Side B connects to `ws://<A-host>:8000`.

## Starting in Hub Worker Mode (wa-hub-v1)

Side A initiates outbound long-polling requests, so no publicly accessible inbound port is required:

```bash
export HUB_POLICY_URL="https://<hub-host>/policy"
export POLICY_ID="MyPolicy_task_v1"   # Used as the worker-key
# If your gateway requires authentication, provide HUB_TOKEN through your secret manager.

python -m real_world_benchmark.serve_policy_worldarena \
  real_world_benchmark.examples.policy_template.policy \
  --hub-url "${HUB_POLICY_URL}" \
  --worker-key "${POLICY_ID}"
```

Alternatively:

```bash
export HUB_POLICY_URL="https://<hub-host>/policy"
export POLICY_ID="MyPolicy_task_v1"
bash scripts/start_policy_hub.sh
```

### Matching the worker-key to the Side B Configuration

The Hub uses `worker_key` to route evaluation tasks to the corresponding policy worker.

- Side A: `--worker-key` / the `POLICY_ID` environment variable.
- Side B: The policy worker key in the task-suite / runner configuration **must match the Side A value exactly**.

If the values do not match, the Hub cannot dispatch inference tasks to your worker.

## Action Dimensions and action_format Conventions

| `action_format` | Typical `actions` shape | Description |
|---|---|---|
| `joint` | `(chunk, 14)` | Absolute joint positions for both arms: the first 7 dimensions are for the left arm, and the last 7 are for the right arm. |
| `joint` (single arm) | `(chunk, 7)` or `(chunk, 8)` | `control_arm` must be specified in the metadata. |
| `eef6d_single` | `(chunk, 10)` | Single-arm eef6d representation in the camera coordinate frame, plus gripper control. |
| `eef6d` | `(chunk, ≥20)` | Dual-arm eef6d representation. |

Return the following fields in `policy_metadata`:

- `action_format`
- `action_dim` / `chunk_size`
- `control_arm` (`left` / `right`) for single-arm control

The framework converts `{"actions": ndarray}` into a canonical `ActionPacket` and sends it back to Side B.

## Legacy Bridge (Required for the Side A new_obs Interface)

The legacy bridge is enabled by default:

1. `ObservationPacket` → `new_obs` (containing `images` / `state` / `prompt` / optional `tactile`)
2. `Policy.infer(new_obs)` → `{"actions": ...}`
3. actions + metadata/timing → `ActionPacket` (passing through `policy_metadata` / `policy_timing`)

If your implementation accepts canonical packets directly rather than using `new_obs`, add `--no-legacy-bridge`. In this mode, you must handle the packets yourself.

### Image Colors (RGB / JPEG)

- Treat `new_obs["images"]` and tactile `rectify` images as **RGB** after decoding with the official bridge.
- Side C creates JPEG payloads for the wire protocol by passing RGB arrays directly to `cv2.imencode`. The bridge decodes them with `cv2.imdecode`, restoring the correct channel order.
- If you decode `frame_bytes` / tactile JPEG payloads yourself using a standard decoder such as PIL, the **red and blue channels will be swapped** (BGR-like ordering). See [Protocol §6.2.1](docs/policy_a_standard_protocol.md).

### Optional Tactile Fields (`new_obs["tactile"]`)

For tactile tasks, the bridge also populates the following fields:

- `tactile[role]`: A dictionary of fields for each tactile pad. Common keys include `rectify` / `force` / `wrench_6d`; extended fields include `marker2d` / `mesh3dflow`.
- `tactile_profile`: Profiles such as `tactile_raw` (guarantees `rectify`) or `tactile_derived` (guarantees `force` + `wrench_6d`).
- `tactile_history[role]`: An optional history stack with time as the leading dimension.

For the complete mapping between wire-protocol `field_type` values (such as `rectify_bgr` and `force_xyz`) and legacy keys, as well as role naming conventions, see [Side A Standard Protocol §6.5](docs/policy_a_standard_protocol.md). Note that `rectify_bgr` is the wire-protocol name; the decoded `rectify` image from the bridge must be treated as RGB.

## Documentation

- [Side A Standard Protocol](docs/policy_a_standard_protocol.md) (including tactile field descriptions)
- [Side A Standard Protocol (Vision Only)](docs/policy_a_standard_protocol_vision_only.md)
- [New Policy Integration Guide](docs/new_policy_integration.md)
- [Hub API](docs/wa-hub-v1-api.md)

## Local Smoke Test

```bash
# Load the policy and run inference once
python -c "
from real_world_benchmark.policy_loader import load_policy
import numpy as np
mod = load_policy('real_world_benchmark.examples.policy_template.policy')
p = mod.Policy()
out = p.infer({'images': {'cam_high': np.zeros((64,64,3), dtype=np.uint8)}, 'prompt': 'demo', 'state': np.zeros(14, dtype=np.float32)})
assert out['actions'].ndim == 2
print('ok', out['actions'].shape)
"

python -m real_world_benchmark.serve_policy_worldarena --help
```
