# Self-Contained ComfyUI-AnimateDiff Local Automation

This repository provides a local execution environment for AnimateDiff (Stable Diffusion 1.5) video generation, tailored for local environments with limited VRAM. The pipeline is designed for creating lightweight 2D frame-by-frame style animation using ComfyUI.

## Hardware & Environmental Constraints (The Swainsboro Rig)
* **OS:** Windows local environment.
* **GPU:** NVIDIA RTX 2060 (6GB VRAM) or similar.
* **Architecture Strategy:** SD 1.5 checkpoints run natively within ~2.5GB–3.5GB VRAM. Fast inference (under 60s per clip) using AnimateDiff-Evolved, context windows, and frame-stepping to simulate traditional 2D animation without out-of-memory errors.

## Technical Architecture & Tooling

1. **Base Engine:** Stable Diffusion 1.5 (2D/Anime/Toon fine-tuned checkpoints like ToonYou or Flat-2D-Animerge).
2. **Motion Modules:** `mm_sd_v15_v3.ckpt` or `AnimateDiff-Lightning` LoRA.
3. **Core ComfyUI Nodes:**
   * `AnimateDiff-Evolved`
   * `AnimateDiff Loader`
   * `Context Options` (Context Length: 16, Overlap: 4)
   * `FreeInit` (optional temporal filter)
   * `ComfyUI-VideoHelperSuite` (VHS Video Combine).
4. **Animation Timing Presets:** Native render target at 8 FPS (animating on 3s) or 12 FPS (animating on 2s) at 512x512 to achieve an authentic hand-drawn frame-by-frame aesthetic without optical flow melting.
5. **Launch Arguments:** `--medvram` and standard PyTorch FP16 execution flags.

## Setup Instructions

1. **Download ComfyUI Portable**
   Download the official ComfyUI Windows Portable release from the [ComfyUI GitHub Releases page](https://github.com/comfyanonymous/ComfyUI/releases).
   Extract it directly into the root folder of this repository so that a folder named `ComfyUI_windows_portable` is present next to `run_animatediff_comfy.bat`.

2. **Download Checkpoints and Motion Modules**
   - Place your preferred SD 1.5 checkpoint (e.g., ToonYou, Flat-2D-Animerge) into `ComfyUI_windows_portable/ComfyUI/models/checkpoints/`.
   - Download the `mm_sd_v15_v3.ckpt` motion module and place it into `ComfyUI_windows_portable/ComfyUI/custom_nodes/ComfyUI-AnimateDiff-Evolved/models/`.

3. **Launch**
   Double-click `run_animatediff_comfy.bat`.

   The script will:
   - Use the isolated Python environment within `ComfyUI_windows_portable`.
   - Install required dependencies automatically.
   - Clone necessary custom nodes (`ComfyUI-AnimateDiff-Evolved` and `ComfyUI-VideoHelperSuite`).
   - Launch ComfyUI with `--medvram` and FP16 arguments.

## Using the Workflow
Load your AnimateDiff workflow `.json` files from the `workflows/` directory into the ComfyUI web interface. It comes pre-configured with Context Options (Length: 16, Overlap: 4) and timing presets for 8/12 FPS.

## Animation Timing Parameter Tables

For an authentic 2D frame-by-frame aesthetic (avoiding "optical flow melting"):
* **8 FPS:** Animating on 3s. Good for stylized, choppy animation.
* **12 FPS:** Animating on 2s. Smoother, traditional anime timing.
* **Resolution:** 512x512

Outputs will be processed by the worker-sower (batch queue management utility) and saved to `ComfyUI_windows_portable/ComfyUI/output`. Output renaming utilities are also provided.
