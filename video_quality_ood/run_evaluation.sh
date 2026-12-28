#!/bin/bash
set -euo pipefail

# Usage: run_evaluation.sh <MODEL_NAME> <GEN_VIDEO_DIR> <SUMMARY_JSON> <METRIC_LIST> [CONFIG_PATH]
# METRIC_LIST example: "image_quality,photometric_smoothness"

ROOT_DIR=$(cd -- "$(dirname "${BASH_SOURCE[0]}")" && pwd)
MODEL_NAME=${1:-}
GEN_VIDEO_DIR=${2:-}
SUMMARY_JSON=${3:-}
RAW_METRICS=${4:-}
CONFIG_PATH=${5:-"$ROOT_DIR/config/config.yaml"}
if [ -z "$MODEL_NAME" ] || [ -z "$GEN_VIDEO_DIR" ] || [ -z "$SUMMARY_JSON" ] || [ -z "$RAW_METRICS" ]; then
    echo "Usage: $0 <MODEL_NAME> <GEN_VIDEO_DIR> <SUMMARY_JSON> <METRIC_LIST> [CONFIG_PATH]"
    exit 1
fi

# Keep the caller's working directory for user-supplied paths.
CLEAN_METRICS=${RAW_METRICS//,/ }
read -r -a REQUESTED <<< "${CLEAN_METRICS//\"/ }"
METRIC_ARRAY=()
for metric in "${REQUESTED[@]}"; do
    if [[ "$metric" == "action_following" ]]; then
        echo "Skipping action_following: its separate scripts are not included in this release." >&2
    else
        METRIC_ARRAY+=("$metric")
    fi
done
if (( ${#METRIC_ARRAY[@]} == 0 )); then
    echo "Specify at least one available standard metric." >&2
    exit 1
fi

# Activate environment
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate WorldArena

echo ">>> Running preprocessing for standard metrics..."
python "$ROOT_DIR/preprocess_datasets.py" --summary_json "$SUMMARY_JSON" --gen_video_dir "$GEN_VIDEO_DIR" --config_path "$CONFIG_PATH"
echo ">>> Running processing (resize and detection)..."
python "$ROOT_DIR/processing/video_resize.py" --config_path "$CONFIG_PATH"
python "$ROOT_DIR/processing/detection_tracking.py" --config_path "$CONFIG_PATH" --detect_gt

echo ">>> Starting standard evaluation: ${METRIC_ARRAY[*]}"
python "$ROOT_DIR/evaluate.py" --dimension "${METRIC_ARRAY[@]}" --config "$CONFIG_PATH" --overwrite
echo ">>> All evaluations finished"
