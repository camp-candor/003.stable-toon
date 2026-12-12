import os
import sys
import subprocess
from pathlib import Path

def install_requirements():
    print("Installing requirements...")
    subprocess.check_call([
        sys.executable, "-m", "pip", "install",
        "torch", "torchvision", "torchaudio", "xformers", "safetensors", "imageio", "imageio-ffmpeg"
    ])

def clone_repos(custom_nodes_path):
    # AnimateDiff Evolved
    ade_node_path = custom_nodes_path / "ComfyUI-AnimateDiff-Evolved"
    if not ade_node_path.exists():
        print("Cloning ComfyUI-AnimateDiff-Evolved...")
        subprocess.call(["git", "config", "--global", "core.longpaths", "true"])
        subprocess.check_call([
            "git", "clone",
            "https://github.com/Kosinkadink/ComfyUI-AnimateDiff-Evolved.git",
            str(ade_node_path)
        ])
    else:
        print("ComfyUI-AnimateDiff-Evolved custom node folder already exists.")

    # Video Helper Suite
    vhs_node_path = custom_nodes_path / "ComfyUI-VideoHelperSuite"
    if not vhs_node_path.exists():
        print("Cloning ComfyUI-VideoHelperSuite...")
        subprocess.check_call([
            "git", "clone",
            "https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite.git",
            str(vhs_node_path)
        ])
    else:
        print("ComfyUI-VideoHelperSuite already exists.")

def main():
    cwd = Path.cwd()
    comfyui_dir = cwd / "ComfyUI_windows_portable" / "ComfyUI"

    if not comfyui_dir.exists():
        comfyui_dir = cwd / "ComfyUI"
        if not comfyui_dir.exists():
            print("ComfyUI directory not found. Creating custom_nodes directory fallback...")
            comfyui_dir.mkdir(parents=True, exist_ok=True)

    custom_nodes_path = comfyui_dir / "custom_nodes"
    custom_nodes_path.mkdir(parents=True, exist_ok=True)

    install_requirements()
    clone_repos(custom_nodes_path)

    print("\n==========================================")
    print("Setup complete! You can now run the batch file.")
    print("==========================================")

if __name__ == "__main__":
    main()
