# Maintainer: lucas007 <lucaszhou007@163.com>

# FastSLM: Hierarchical Temporal Abstraction for Efficient Long-Form Speech
# Adaptation (EMNLP 2026 Findings) on the ROCm python stack
# (architecture-neutral, same pattern as funasr-rocm-git / mineru-rocm).
#
# Upstream is a research repo with NO Python packaging metadata and NO git
# tags: the library is the top-level `models` namespace package
# (models/model.py + models/modeling_whisper.py), used exactly as the
# upstream README shows: `from models.model import FastSLM`. We therefore
# install the module files directly into site-packages and pin a
# main-branch commit (lilac advances _commit; pkgver() falls back to
# r<revcount>.g<sha> because the repo carries no tags).
#
# torch/torchaudio come from a python-pytorch-rocm-arch-bundle implementation
# the user picks at install time (e.g. python-pytorch-rocm-gfx90a for
# gfx90a / MI210) — the concrete stack is NOT pinned here. The code itself
# has no CUDA-specific calls: torch.cuda.* maps to HIP on ROCm torch.
#
# Upstream requirements.txt lists torch/torchaudio/peft/librosa/gradio/
# transformers/accelerate/openai-whisper/torchao/soundfile for their
# training environment; only the modules the shipped code actually imports
# are hard dependencies here (gradio/torchao are unused by models/*.py;
# accelerate arrives transitively via python-peft). librosa/soundfile are
# only used by the README's inference example, so they stay optional.
#
# Model weights are NOT bundled: load them from Hugging Face
# (okestro-ai-lab/FastSLM, okestro-ai-lab/FastSLM-ASR) or the Google Drive
# checkpoint linked in the upstream README.

_commit='2cdc7aba481554282c5da9740c7166e537f7e094'
pkgname=fastslm-rocm-git
pkgver=r135.g2cdc7ab
pkgrel=2
pkgdesc='FastSLM long-form speech understanding SLM (EMNLP 2026 Findings; ROCm python stack)'
arch=('any')
url='https://github.com/Lee-junseok1025/FastSLM'
license=('Apache-2.0')
depends=(
  'python'
  # Virtual meta package: satisfied by any python-pytorch-rocm-arch-bundle
  # implementation (e.g. python-pytorch-rocm-gfx90a), which provides
  # torch + torchaudio on ROCm.
  'python-pytorch-rocm-arch-bundle'
  'python-numpy'
  # The next three are not in the official repos; each is mirrored by a
  # shadow package in this umbrella repo for chroot builds.
  'python-einops'
  'python-transformers'
  'python-peft'
  # imported unconditionally by models/model.py (whisper.log_mel_spectrogram)
  'python-openai-whisper'
  # used by the bundled fastslm-asr CLI / loader: auto-download weights
  # from Hugging Face and read the safetensors shards
  'python-huggingface-hub'
  'python-safetensors'
  # audio loading / 16 kHz resampling in the CLI
  'python-librosa'
)
optdepends=(
  'python-soundfile: audio I/O'
  'ffmpeg: audio decoding backend (required by the upstream README)'
)
makedepends=('git')
source=(
  "fastslm::git+https://github.com/Lee-junseok1025/FastSLM.git#commit=$_commit"
  fastslm_loader.py
  fastslm-asr
  USAGE.md
)
sha512sums=('f43928d098e5e4cc1bd720c09ac88bd4eddaaf57d730205685e7b9440b542800df985cc288ed7e334d2a8a07b852c50d8fa28a2ae8633d8027869a44c0620fb2'
            '90b13f4aeb03effc53ec953e84404b83fe6530e14c53c893065136e1dbaa67fb66e10aed13938db1424be5ddab73ac727f7bd7837b2c54d4893dd195cbe897ee'
            '2e9568795e4e30e0325b31150c330b74285cb60a298e3fbd147cc51210c047a0e997b43d4713ce87400cc2e5620bc3ff341ae395b9d6dd61a0bab8184d723aaa'
            'f41bbedbde48646c501c26e4944b24b6517b7f0ecff3c214b65f93030fe4be250ada85ad8ff270d0280a2b8b8d9c699dd9f5912b521d98c0ad4f4ba72dd747f3')

pkgver() {
  cd "$srcdir/fastslm"
  # The repo carries no tags; fall back to r<revcount>.g<sha> (same pattern
  # as longcap-code-rocm-git). Once upstream tags a release, the
  # describe-based version supersedes the fallback automatically.
  # NOTE: the fallback must be an explicit if/else — a `describe | sed || …`
  # pipeline never falls back because sed exits 0 on describe's empty output.
  local _d
  if _d="$(git describe --long --tags --abbrev=7 2>/dev/null)"; then
    printf '%s\n' "$_d" | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

package() {
  cd "$srcdir/fastslm"
  # Upstream has no packaging metadata: the library is the top-level
  # `models` namespace package (PEP 420, no __init__.py), imported as
  # `from models.model import FastSLM`.
  local _site
  _site="$(python -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')"
  install -d "$pkgdir/$_site/models"
  install -m644 models/model.py models/modeling_whisper.py -t "$pkgdir/$_site/models"
  # Packaging layer: one-call loader + CLI so a fresh install is usable
  # without re-assembling the research code by hand.
  install -m644 "$srcdir/fastslm_loader.py" "$pkgdir/$_site/fastslm_loader.py"
  install -Dm755 "$srcdir/fastslm-asr" "$pkgdir/usr/bin/fastslm-asr"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/USAGE.md" "$pkgdir/usr/share/doc/$pkgname/USAGE.md"
  # Example inputs referenced by the upstream README (sample_audio/…)
  find sample_audio -type f \
    -exec install -Dm644 {} "$pkgdir/usr/share/$pkgname/{}" \;
}
