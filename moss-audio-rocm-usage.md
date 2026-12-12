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

## Private venv (transformers 4.57.1)

MOSS-Audio's `trust_remote_code` model code targets the **transformers 4.57.1**
API and is broken on 5.x (`WhisperEncoderLayer.forward()` changed its return
type from a tuple to a Tensor, corrupting the audio encoder batch dimension).
Since the rest of the ROCm stack (vLLM, MinerU, …) requires `transformers>=5.10`,
this package ships a private virtualenv at
`/usr/lib/moss-audio-rocm-git/venv`:

- Created with `--system-site-packages`: **all** system pacman Python
  dependencies (torch/torchaudio/ROCm, numpy, safetensors, scipy, …) are
  reused unchanged.
- Only three tightly-coupled packages are pinned inside it: transformers
  4.57.1, tokenizers 0.22.2, huggingface-hub 0.36.2.

Your system `python-transformers` is **not** modified. Always launch
MOSS-Audio through the wrapper so the pinned versions are used:

```bash
moss-audio-infer infer.py          # instead of `python infer.py`
moss-audio-infer app.py            # Gradio web demo
moss-audio-infer -c 'import transformers; print(transformers.__version__)'
```

The wrapper accepts any arguments a normal `python` would; only the
interpreter is swapped.

## Quick start

The wheel installs the `src` package into site-packages. The upstream CLI
scripts are installed as reference docs. Download the model weights first
(the official 4B-Thinking checkpoint, for example):

```bash
hf download OpenMOSS-Team/MOSS-Audio-4B-Thinking --local-dir ./weights/MOSS-Audio-4B-Thinking
```

Then, from a checkout of the repo (needed for the audio fixtures and to
point `infer.py` at the weights), run through the wrapper:

```bash
moss-audio-infer infer.py
# or override the model id via the environment used by src/hf_inference.py:
MOSS_AUDIO_MODEL_ID=OpenMOSS-Team/MOSS-Audio moss-audio-infer app.py
```

Model weights are not bundled — they download on first use via
HuggingFace. `ffmpeg` is optional and only needed by the Gradio demo to
convert video inputs to mp3.

## Versioning

`pkgver` is generated from upstream `pyproject.toml` version, the commit
count and the short commit hash (`0.1.0.r17.g66326e6` at packaging time).
lilac tracks upstream main via the GitHub commits API and moves the pinned
`_commit` forward on each new upstream commit.
