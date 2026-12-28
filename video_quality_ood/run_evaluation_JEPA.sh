#!/bin/bash
set -euo pipefail
# Usage: run_evaluation_JEPA.sh <GEN_VIDEO_DIR> <GT_VIDEO_DIR>

GEN_VIDEO_DIR=${1:?supply a generated video directory}
GT_VIDEO_DIR=${2:-${REAL_DIR_TO_GT:?supply a ground-truth video directory}}

ROOT_DIR=$(cd -- "$(dirname "${BASH_SOURCE[0]}")" && pwd)
OUTPUT_ROOT="$ROOT_DIR/output_JEDi"

mkdir -p "$OUTPUT_ROOT"
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate WorldArena_JEPA

python "$ROOT_DIR/JEDi/batch.py" \
	--real_dir "$GT_VIDEO_DIR" \
	--gen_dir "$GEN_VIDEO_DIR" \
    --save_intersection "$ROOT_DIR/JEDi/intersection_names.json" \
    --output_root "$OUTPUT_ROOT"

