# Maintainer: lucas007 <lucaszhou007@163.com>

# FunASR on the gfx90a (MI210) ROCm stack. The version follows the upstream
# GitHub release tag: the git source is pinned with #tag= and pkgver shows
# the release version (e.g. 1.4.29), not a main-branch commit count. lilac
# detects new releases via releases.atom and moves _tag/pkgver forward
# together via pre_build_script (see lilac.yaml).
# Torch/torchaudio come exclusively from the gfx90a-only AMD prebuilt stack
# (python-pytorch-rocm-gfx90a, which provides python-pytorch and
# python-torchaudio) — do not substitute the generic CPU/CUDA builds.
# Upstream declares "modelscope" as a hard dependency; the CLI's default
# --hub ms download path needs it, so it stays in depends (its AUR package is
# mirrored by the python-modelscope / python-modelscope-hub shadow packages
# in this repo for future chroot builds).
pkgname=funasr-rocm-gfx90a-git
_tag='v1.4.29'
pkgver=1.4.29
pkgrel=3
pkgdesc='OpenAI-compatible speech recognition toolkit with an agent-friendly CLI, gfx90a ROCm stack'
arch=('any')
url='https://github.com/modelscope/FunASR'
license=('MIT')
depends=(
  'python>=3.11'
  # gfx90a-only torch 2.15 / torchaudio 2.11 with MI210 kernels.
  'python-pytorch-rocm-gfx90a'
  # audio / numerics core
  'python-numpy'
  'python-scipy'
  'python-librosa'
  'python-soundfile'
  # config & download
  'python-omegaconf'
  'python-yaml'
  'python-modelscope'
  'python-huggingface-hub'
  'python-requests'
  'python-tqdm'
  # model loading / tokenizers
  'python-safetensors'
  'python-sentencepiece'
  'python-tiktoken'
  # multilingual tokenizers / hotword fuzzing / misc
  'python-jieba'
  'python-jamo'
  'python-jaconv'
  'python-rapidfuzz'
  # imported unconditionally by funasr.metrics.common and the paraformer
  # scorer chain (not declared in upstream metadata, but CLI-critical)
  'python-six'
  'python-threadpoolctl'
  # funasr-server entry points
  'python-websockets'
  # Model backends / CLI entry points are shipped as hard dependencies:
  # fun-asr-nano / Qwen-Audio LLM models import transformers at load time;
  # funasr-hydra / funasr-train / funasr-export need hydra-core, tensorboardx
  # for training logs, and cam++ diarization uses umap-learn for clustering.
  'python-transformers'
  'python-hydra-core'
  'python-tensorboardx'
  'python-umap-learn'
)
optdepends=(
  'python-vllm-rocm-aiter-gfx90a-git: gfx90a-patched vLLM engine for FunASR JEV models'
)
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
provides=('funasr' 'funasr-rocm')
conflicts=('funasr' 'funasr-rocm-git' 'funasr-rocm')
source=(
  "funasr::git+https://github.com/modelscope/FunASR.git#tag=$_tag"
  funasr-gfx90a-example.md
  funasr-lazy-kaldiio.patch
)
sha512sums=('SKIP'
            'f407f49ebc33ce98390702d4ed2a2ec6d5c0397a5a7aa6b20452213fc646fb32e9096c7e6048f08481993852011a12c33e0d2fc412573a7fbef22ffc249b4909'
            '73964ae0d937af64335efad9040a10ff5259cb2d97b07bb9014bdc47448382e25df9da8db5e952ada2960e0c23dd279fcfc7de77f383ffb88e7f021dffd8367e')

pkgver() {
  cd "$srcdir/funasr"
  # Match only vX.Y.Z release tags; the repo also carries runtime-* tags.
  # Pinned on a tag this yields the plain release version (1.4.29); the
  # r-revision conversion only kicks in when the checkout sits ahead of the
  # last release tag (manual builds from main).
  git describe --tags --match 'v[0-9]*' |
    sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$srcdir/funasr"
  patch -p1 -i "$srcdir/funasr-lazy-kaldiio.patch"
  # setup.py declares setup_requires=["numpy", "pytest-runner"]; pytest-runner
  # is a test-only hook, is not packaged in the official repos, and is never
  # needed for a wheel build. Strip it so setuptools' build backend does not
  # enforce it under --no-isolation (numpy stays and is installed).
  sed -i '/pytest-runner/d' setup.py
  # torch_complex is optional (legacy ESPnet frontends only; upstream ships
  # no free license for it) but several modules print an import-time notice
  # to STDOUT, polluting CLI output. Replace the prints so stdout stays
  # result-only; the failed imports are still recorded by
  # funasr.get_import_errors().
  grep -rl 'print("Please install torch_complex firstly")' funasr |
    xargs -r sed -i 's/print("Please install torch_complex firstly")/pass/'
  # Same idea for the model-load banner in version_checker.py: keep it but
  # send it to stderr so stdout carries only the recognition result.
  sed -i '1i import sys' funasr/utils/version_checker.py
  sed -i 's/print(f"funasr version: {current_version}.")/print(f"funasr version: {current_version}.", file=sys.stderr)/' \
    funasr/utils/version_checker.py
}

build() {
  cd "$srcdir/funasr"
  python -m build --wheel --no-isolation
}

check() {
  cd "$srcdir/funasr"
  # Walk-import smoke test: funasr records (non-fatal) import errors for
  # optional features; fail only if a CLI-critical module failed to import.
  python - <<'PYEOF'
import funasr
from funasr import __version__, get_import_errors

errs = get_import_errors()

critical = [
    name for name in errs
    if name in ('funasr.cli', 'funasr.auto.auto_model', 'funasr.utils.load_utils')
    or name.startswith((
        'funasr.models.sense_voice.',
        'funasr.models.paraformer.',
        'funasr.models.ct_transformer.',
        'funasr.models.fsmn_vad',
        'funasr.models.campplus.',
        'funasr.frontends.wav_frontend',
    ))
]
# Surface the underlying error text, not just the module names: the cause
# (e.g. a ModuleNotFoundError on a chroot-missing third-party package) is
# what makes this diagnosable from the build log alone.
assert not critical, f'CLI-critical modules failed to import: {[(c, errs.get(c)) for c in critical]}'
assert __version__
print(f'funasr {__version__}: CLI-critical modules import cleanly')
PYEOF
}

package() {
  cd "$srcdir/funasr"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  # gfx90a usage notes: agent-friendly CLI, stack chain, optional deps.
  install -Dm644 "$srcdir/funasr-gfx90a-example.md" \
    "$pkgdir/usr/share/doc/$pkgname/funasr-gfx90a-example.md"
}
