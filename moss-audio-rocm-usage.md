# MOSS-Audio (ROCm python stack, git version)

This package ships the [OpenMOSS/MOSS-Audio](https://github.com/OpenMOSS/MOSS-Audio)
audio-understanding project: the importable `src` library, the `infer.py`
HuggingFace inference CLI and the `app.py` Gradio demo, built from the
upstream main-branch HEAD (the project publishes no release tags).

## ROCm stack

Torch and torchaudio are **not** pinned to upstream's CUDA `torch-runtime`
extra. They come from whichever `python-pytorch-rocm-arch-bundle`
implementation you install, for example:

- `python-pytorch-rocm-gfx90a` (MI210 / gfx90a)

That virtual package provides both `python-pytorch` and `python-torchaudio`,
so `src/audio_io.py` and `src/modeling_moss_audio.py` import cleanly on ROCm.
Install one implementation before using MOSS-Audio:

```bash
sudo pacman -S python-pytorch-rocm-gfx90a moss-audio-rocm-git
```

## Quick start

The wheel installs the `src` package into site-packages. The upstream CLI
scripts are installed as reference docs:

```bash
# inspect the bundled docs / demo
ls /usr/share/doc/moss-audio-rocm-git/

# from a checkout of the repo (needed for model weights/audio fixtures):
MOSS_AUDIO_MODEL_ID=OpenMOSS-Team/MOSS-Audio python infer.py
python app.py   # Gradio web demo
```

Model weights are not bundled — they download on first use via
HuggingFace. `ffmpeg` is optional and only needed by the Gradio demo to
convert video inputs to mp3.

## Versioning

`pkgver` is generated from upstream `pyproject.toml` version, the commit
count and the short commit hash (`0.1.0.r17.g66326e6` at packaging time).
lilac tracks upstream main via the GitHub commits API and moves the pinned
`_commit` forward on each new upstream commit.
