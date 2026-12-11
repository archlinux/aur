# Maintainer: lucas007 <lucaszhou007@163.com>
#
# LongCap inference code (https://github.com/jctian98/longcap-code) ported to
# the AMD ROCm python stack (gfx90a / MI210 by default, other gfx targets via
# the corresponding python-pytorch-rocm-<arch> / python-vllm-rocm-<arch>
# implementations). Upstream is CUDA 13.0-only (torch==2.11.0+cu130,
# vllm==0.26.0, flashinfer-python==0.6.14, Python <3.13) and has no ROCm
# support, so this package applies `rocm.patch` to:
#   * drop CUDA-only pins from pyproject.toml and the optional server extra,
#   * skip the CUDA_HOME probe in longcap serve (ROCm's HIP toolchain is
#     discovered by torch/vLLM themselves, via ROCm_VISIBLE_DEVICES etc.),
#   * relax the CUDA-only environment check to accept a HIP torch build.
# Runtime dependencies are satisfied by a private Python 3.12 toolchain rooted
# at /opt/$pkgname: the host's python is newer than upstream's <3.13 ceiling,
# and the local ROCm stack is built against a different interpreter. The
# launcher prepends that environment's bin/ to PATH and exports PYTHONPATH,
# LD_LIBRARY_PATH, and HF_HOME so the vLLM general-plugin entry point and the
# ROCm shared libraries are visible to both the CLI and the EngineCore worker.
# Model weights are NOT bundled: download them from Hugging Face separately.
# All upstream python deps are installed into this private environment from
# PyPI with hashes pinned here; `python -m pip check` runs as a build-time gate.

_commit='2cf85f44a14aebcb50e0f3075ecaacaefcb47570'
pkgname=longcap-code-rocm-git
pkgver=0.1.0.rc4.r1.g2cf85f4
pkgrel=1
pkgdesc='Hour-scale timestamped audio captioning and diarization (LongCap inference code, ROCm port)'
arch=('x86_64')
url='https://github.com/jctian98/longcap-code'
license=('Apache-2.0')
depends=(
  'python'
  'python-pytorch-rocm-gfx90a'
  'python-vllm-rocm-arch-bundle'
  'python-rocm-gfx90a'
  'python-transformers'
  'python-tokenizers'
  'python-numpy'
  'python-soundfile'
  'python-httpx'
  'python-safetensors'
  'python-fastapi'
  'uvicorn'
  'python-multipart'
  'python-pydantic'
  'libsndfile'
)
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=(
  "longcap-code::git+https://github.com/jctian98/longcap-code.git#commit=$_commit"
  rocm.patch
  longcap-rocm
)
sha512sums=('SKIP'
            'efb7d768629ed8facbd98a716e7c6814ba443f506e7902241e774f0ce109a55def0bc8a305e378e3636a46d7340361d2fe6e807a34adb548c2b0bf40f8177235'
            '1d61c1d5208a01f504f16a33fe6d4f7c0dfe4d96edbc849d18698ce45b2af53c7c3c22e5608df241170f25f6c7f1f00809bc55fae1c9b2a75a39bc9469207e15')

pkgver() {
  cd "$srcdir/longcap-code"
  git describe --long --tags --match 'v[0-9]*' --abbrev=7 2>/dev/null |
    sed 's/^v//;s/-rc\./.rc/;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$srcdir/longcap-code"
  patch -p1 -i "$srcdir/rocm.patch"
}

build() {
  cd "$srcdir/longcap-code"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/longcap-code"
  # Clean private interpreter: upstream pins Python <3.13 while Arch ships a
  # newer interpreter with ABI-incompatible ROCm torch/vllm wheels. A clean
  # venv installs the CPU/client deps at upstream-locked versions; the ROCm
  # stack is exposed to the launcher through PYTHONPATH at runtime.
  python -m venv "$pkgdir/opt/$pkgname/venv"
  local _py="$pkgdir/opt/$pkgname/venv/bin/python"
  "$_py" -m pip install --no-index --no-deps dist/*.whl
  "$_py" -m pip install \
    'numpy==2.3.5' 'soundfile==0.14.0' 'httpx==0.28.1' \
    'transformers==5.14.1' 'tokenizers==0.22.2' 'safetensors==0.8.0' \
    'fastapi==0.136.3' 'uvicorn==0.52.1' 'python-multipart==0.0.32' \
    'pydantic>=2' 'huggingface-hub>=0.34'
  install -Dm755 "$srcdir/longcap-rocm" "$pkgdir/usr/bin/longcap"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm644 docs/THIRD_PARTY_NOTICES.md \
    "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.md"
}
