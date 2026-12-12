import os
import argparse
import glob
import time
from pathlib import Path

def get_creation_time(item):
    return item.stat().st_ctime

def main():
    parser = argparse.ArgumentParser(description="Rename sequential video outputs to a specific prefix")
    parser.add_argument("--dir", type=str, default="ComfyUI_windows_portable/ComfyUI/output", help="Directory containing the output files")
    parser.add_argument("--prefix", type=str, default="animation_out", help="Prefix for the renamed files")
    parser.add_argument("--ext", type=str, default="mp4", help="Extension of the files to rename")
    args = parser.parse_args()

    target_dir = Path(args.dir)

    if not target_dir.exists():
        print(f"Directory {target_dir} does not exist.")
        return

    # Find all files with the specific extension
    search_pattern = target_dir / f"*.{args.ext}"
    files = list(target_dir.glob(f"*.{args.ext}"))

    if not files:
        print(f"No .{args.ext} files found in {target_dir}")
        return

    # Sort files by creation time to rename sequentially
    files.sort(key=get_creation_time)

    renamed_count = 0
    for index, file_path in enumerate(files):
        # Don't rename files that already match the target pattern perfectly
        if file_path.name.startswith(f"{args.prefix}_"):
            continue

        new_name = f"{args.prefix}_{index:04d}.{args.ext}"
        new_path = file_path.with_name(new_name)

        # Handle collision
        counter = index
        while new_path.exists():
            counter += 1
            new_name = f"{args.prefix}_{counter:04d}.{args.ext}"
            new_path = file_path.with_name(new_name)

        try:
            file_path.rename(new_path)
            print(f"Renamed: {file_path.name} -> {new_name}")
            renamed_count += 1
        except Exception as e:
            print(f"Failed to rename {file_path.name}: {e}")

    print(f"Renaming complete. {renamed_count} files renamed.")

if __name__ == "__main__":
    main()
