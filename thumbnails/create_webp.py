#!/usr/bin/env python3

from pathlib import Path
from PIL import Image

ORIGINAL_DIR = Path(r"C:\Users\NT940XGQ\Desktop\thumbnails\original")
THUMB_DIR = Path(r"C:\Users\NT940XGQ\Desktop\thumbnails\webp_thumbnails")
THUMB_WIDTH = 360
THUMB_HEIGHT = 180

THUMB_DIR.mkdir(parents=True, exist_ok=True)

def main():
    print("Creating WebP thumbnails from PNG originals\n")

    png_files = list(ORIGINAL_DIR.glob("*.png"))
    if not png_files:
        print("No PNG files found!")
        return

    print(f"Found {len(png_files)} PNG files\n")

    success = 0
    for idx, png_path in enumerate(sorted(png_files), 1):
        item_id = png_path.stem
        print(f"[{idx}] {item_id}")

        try:
            # Open and resize
            img = Image.open(png_path)
            print(f"     Original size: {img.size}")

            # Resize to 400x200
            thumbnail = img.resize((THUMB_WIDTH, THUMB_HEIGHT), Image.Resampling.LANCZOS)

            # Save as WebP
            webp_path = THUMB_DIR / f"{item_id}.webp"
            thumbnail.save(webp_path, "WEBP", quality=80)

            webp_size = webp_path.stat().st_size / 1024
            print(f"     Saved: {item_id}.webp ({webp_size:.0f}KB)\n")
            success += 1
        except Exception as e:
            print(f"     Error: {e}\n")

    print("=" * 60)
    print(f"Complete! {success}/{len(png_files)} converted")
    print(f"Output: {THUMB_DIR}")
    print("=" * 60)

if __name__ == "__main__":
    main()
