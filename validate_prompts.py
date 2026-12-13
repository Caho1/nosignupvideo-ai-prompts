#!/usr/bin/env python3
"""Validate prompts/dataset.json schema and canonical nosignupvideo.com URLs."""
import json
import sys
from pathlib import Path

REQUIRED_FIELDS = {
    "id",
    "category",
    "mode",
    "recommended_model",
    "aspect_ratio",
    "camera_motion",
    "prompt",
    "negative_guidance",
    "try_url",
}
VALID_MODES = {"image-to-video", "text-to-video"}


def main() -> int:
    path = Path(__file__).parent / "prompts" / "dataset.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    prompts = data.get("prompts", [])
    if not isinstance(prompts, list) or len(prompts) < 20:
        print("ERROR: expected at least 20 prompt entries", file=sys.stderr)
        return 1

    seen_ids = set()
    for idx, item in enumerate(prompts, 1):
        missing = REQUIRED_FIELDS - set(item.keys())
        if missing:
            print(f"ERROR: entry #{idx} missing fields: {sorted(missing)}", file=sys.stderr)
            return 1
        pid = item["id"]
        if pid in seen_ids:
            print(f"ERROR: duplicate id '{pid}'", file=sys.stderr)
            return 1
        seen_ids.add(pid)
        if item["mode"] not in VALID_MODES:
            print(f"ERROR: invalid mode '{item['mode']}' on {pid}", file=sys.stderr)
            return 1
        if not item["try_url"].startswith("https://nosignupvideo.com/"):
            print(f"ERROR: invalid try_url '{item['try_url']}' on {pid}", file=sys.stderr)
            return 1
        if len(item["prompt"]) < 40:
            print(f"ERROR: prompt too short on {pid}", file=sys.stderr)
            return 1

    print(f"OK: validated {len(prompts)} prompts across {len({p['category'] for p in prompts})} categories.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
