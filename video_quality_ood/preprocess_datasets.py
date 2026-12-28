import json
import os
import cv2
import shutil
import argparse
from pathlib import Path
from tqdm import tqdm
from processing.evaluation_paths import ROOT, load_config

def parse_args():
    parser = argparse.ArgumentParser(description="Dataset structure preprocessing script")
    parser.add_argument("--summary_json", type=str, required=True, help="Path to summary.json")
    parser.add_argument("--gen_video_dir", type=str, required=True, help="Path to generated videos (e.g., Genie_agi_out_sort)")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--output_base", default=ROOT / "data", help="Output base directory")
    output.add_argument("--config_path", help="Use data.gt_path and data.val_base from this YAML")
    return parser.parse_args()

def extract_frames(video_path, output_dir):
    """Extract a video into individual frames."""
    os.makedirs(output_dir, exist_ok=True)
    cap = cv2.VideoCapture(str(video_path))
    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        # Format as frame_00000.jpg
        frame_name = f"frame_{frame_count:05d}.jpg"
        cv2.imwrite(os.path.join(output_dir, frame_name), frame)
        frame_count += 1
    cap.release()

def process_item(item, gen_video_dir, gt_base, val_base, summary_dir):
    gt_video_path = (summary_dir / item["gt_path"]).resolve()
    parts = Path(item["gt_path"]).parts
    # Expected suffix: <task>/<split>/<view>/<stream>/<episode>.mp4
    if len(parts) < 5 or parts[-5] in ("..", "/"):
        raise ValueError(f"Missing task in gt_path: {item['gt_path']}")
    id1, id2 = parts[-5], parts[-1].split('.')[0]
    
    # Build GT path structure
    gt_root = gt_base / id1 / id2
    prompt_dir = gt_root / "prompt"
    video_dir_gt = gt_root / "video"
    
    os.makedirs(prompt_dir, exist_ok=True)
    os.makedirs(video_dir_gt, exist_ok=True)
    
    # Save prompt.txt
    prompt_content = item["prompt"][0] if isinstance(item["prompt"], list) else item["prompt"]
    with open(prompt_dir / "prompt.txt", "w", encoding="utf-8") as f:
        f.write(prompt_content)
        
    # Save init_frame.png
    src_image = summary_dir / item["image"]
    if src_image.exists():
        shutil.copy2(src_image, prompt_dir / "init_frame.png")
        
    # Unpack GT video frames
    if gt_video_path.exists():
        extract_frames(gt_video_path, video_dir_gt)

    # Build generated path structure
    gen_root_1 = val_base / id1 / id2 / "1"
    video_dir_gen_1 = gen_root_1 / "video"
    os.makedirs(video_dir_gen_1, exist_ok=True)
    
    # Find generated video (format 327_651177.mp4)
    target_gen_video_1 = Path(gen_video_dir)/ f"{id1}_{id2}.mp4"
    if target_gen_video_1.exists():
        extract_frames(target_gen_video_1, video_dir_gen_1)
    else:
        print(f"Warning: Generated video not found for {id1}_{id2}")


def main():
    args = parse_args()
    
    summary_dir = Path(args.summary_json).resolve().parent
    if args.config_path:
        paths = load_config(args.config_path)["data"]
        gt_base, val_base = Path(paths["gt_path"]), Path(paths["val_base"])
    else:
        gt_base = Path(args.output_base) / "gt_dataset"
        val_base = Path(args.output_base) / "generated_dataset"

    with open(args.summary_json, 'r', encoding='utf-8') as f:
        data = json.load(f)

    print(f">>> Starting preprocessing for {len(data)} items...")
    for item in tqdm(data):
        process_item(item, args.gen_video_dir, gt_base, val_base, summary_dir)

    print(f"\n>>> Preprocessing Complete. Frames saved in: {gt_base} and {val_base}")

if __name__ == "__main__":
    main()
