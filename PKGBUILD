# Maintainer: lucas007 <lucaszhou007@163.com>
#
# SGLang gfx90a (MI210/MI250) build from jdjingdian's fork. The upstream's
# main branch is CUDA-oriented; the gfx90a work (HIP MegaMoE/INT4/INT8
# kernels, QSA Triton MQA, gfx90a sgl-kernel enablement, aiter import guards)
# lives on the dedicated `mi210-gfx90a` branch. We pin that branch's commit
# so builds are reproducible and lilac can move _commit forward on new
# gfx90a-branch commits (the AUR gate needs a non-pkgrel diff for -git pkgs).
#
# Build notes:
# - Use pyproject_other.toml: its base deps are tiny and its runtime
#   extras are device-agnostic. The default pyproject.toml pins CUDA-only
#   wheels (torch==2.14.1, flashinfer[cu13], nvidia-*) that do not exist for
#   gfx90a. Arch runtime deps are declared explicitly in depends below.
# - SGLANG_BUILD_RUST_EXTS=none: the Rust multimodal image-pipeline
#   extensions need a full cargo toolchain and are not required for the
#   gfx90a inference path; disabling them yields a pure-Python wheel.
# - GPU stack: gfx90a torch comes from python-pytorch-rocm-gfx90a (AMD SDK
#   wheel layer). SGLang is its own serving engine and does NOT depend on
#   vLLM; never use the stock python-pytorch (CUDA) on this machine.
pkgname=sglang-rocm-gfx90a
_commit=7724dd6fc33dc72c5db46f1850e98db23a8efcee
pkgver=0.5.12.r24497.g7724dd6
pkgrel=1
pkgdesc='Fast serving framework for LLMs and multimodal models (jdjingdian gfx90a/MI210 fork)'
arch=('x86_64')
url='https://github.com/jdjingdian/sglang'
license=('Apache-2.0')
depends=(
  'python>=3.11'
  'python-pytorch-rocm-gfx90a'
  'python-transformers'
  'python-tokenizers'
  'python-aiohttp'
  'python-numpy'
  'python-requests'
  'python-einops'
  'python-fastapi'
  'python-msgspec'
  'python-orjson'
  'python-packaging'
  'python-psutil'
  'python-pydantic'
  'python-python-multipart'
  'python-pybase64'
  'python-partial-json-parser'
  'python-pyzmq'
  'python-scipy'
  'python-sentencepiece'
  'python-setproctitle'
  'python-soundfile'
  'python-tqdm'
  'python-urllib3'
  'uvicorn'
  'python-pillow'
  'python-openai'
  'ipython'
  'python-anthropic'
  'python-datasets'
  'python-grpcio'
  'python-tiktoken'
  'python-uvloop'
  'python-protobuf'
  'python-prometheus_client'
  'ninja'
  'python-blake3'
  'python-compressed-tensors'
  'python-xgrammar'
  'python-outlines'
  'python-llguidance'
  'python-mistral-common'
  'python-modelscope-git'
)
makedepends=(
  'git'
  'python-build'
  'python-installer'
  'python-wheel'
  'python-setuptools'
  'python-setuptools-scm'
  'python-setuptools-rust'
)
optdepends=(
  'python-tilelang: DeepSeek V4 model support'
  'python-timm: vision model library'
  'python-gguf: GGUF model support'
  'python-accelerate: ModelOpt quantization and accelerate device-map paths (guarded import, upstream lists it only in the diffusion/test extras)'
)
conflicts=('sglang' 'sglang-git')
provides=('sglang')
options=('!debug')
source=("$pkgname::git+https://github.com/jdjingdian/sglang.git#commit=$_commit")
sha512sums=('SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  # No tags are reachable on mi210-gfx90a; use upstream commit count + sha.
  printf '0.5.12.r%s.g%s' \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$srcdir/$pkgname/python"
  # Device-agnostic build metadata; upstream's default pyproject pins CUDA wheels.
  cp pyproject_other.toml pyproject.toml
  export SGLANG_BUILD_RUST_EXTS=none
  # setuptools-scm requires a PEP 440 version; the Arch-style r<N>.g<sha>
  # suffix is invalid. Convert 0.5.12.r<N>.g<sha> -> 0.5.12.post<N>+g<sha>.
  export SETUPTOOLS_SCM_PRETEND_VERSION="${pkgver/.r/.post}"
  export SETUPTOOLS_SCM_PRETEND_VERSION="${SETUPTOOLS_SCM_PRETEND_VERSION/.g/+g}"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/$pkgname/python"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 "$srcdir/$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
