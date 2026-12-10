# Maintainer: lucas007 <lucaszhou007@163.com>

# MinerU is a pure-Python document parser. This -git package builds from the
# pinned upstream release tag; the tag determines the commit, so no separate
# _commit variable is needed. GPU acceleration is deliberately NOT baked into
# mineru itself: use an external vLLM server (see gfx90a-mineru-usage.md).
pkgname=mineru-rocm-gfx90a-git
_pkgname=MinerU
_tag=mineru-4.4.2-released
pkgver=4.4.2
pkgrel=4
pkgdesc='Practical document parsing tool (PDF/OFD/EPUB/HTML/images to Markdown/JSON), gfx90a ROCm stack'
arch=('any')
url='https://github.com/opendatalab/MinerU'
license=('LicenseRef-MinerU-Open-Source-License')
depends=(
  'python>=3.11'
  'python-docvortex'
  'python-mineru-vl-utils'
  # -bin variant: the plain python-json-repair name on AUR is an unbuildable
  # orphan (adoption pending); python-json-repair-bin provides it.
  'python-json-repair-bin'
  'python-fastapi-offline'
  'python-click'
  'python-loguru'
  'python-numpy'
  'python-tqdm'
  'python-requests'
  'python-httpx'
  'python-pillow'
  'python-pypdfium2'
  'python-yaml'
  'python-packaging'
  'python-modelscope'
  'python-huggingface-hub'
  'python-filelock'
  'python-openai'
  'python-beautifulsoup4'
  'python-tinycss2'
  'python-aiosqlite'
  'python-watchfiles'
  'python-fastapi'
  'python-multipart'
  'uvicorn'
  'python-pydantic'
  'python-typing_extensions'
  'python-typer'
  'python-rich'
  'python-jieba'
  'python-onnx'
  'python-ftfy'
  'python-shapely'
  'python-pyclipper'
  'python-tokenizers'
  # Directly imported by MinerU's local small-model / OCR paths. Use the
  # gfx90a build (AMD prebuilt torch 2.15 + MI210 kernels); it Provides
  # python-pytorch and conflicts with the generic ROCm/CPU torch builds.
  'python-pytorch-rocm-gfx90a'
  'python-lxml'
  'python-sympy'
  'python-psutil'
  'python-safetensors'
  # The parse server (mineru.parser.api_server) imports transformers
  # directly for the VLM processor path; transformers 5.x additionally
  # requires the HF kernels library when its hub-kernels integration
  # resolves enabled. The runtime sets USE_HUB_KERNELS=0 on this network
  # (huggingface.co unreachable), but keep the library declared so the
  # version check never blocks startup.
  'python-transformers'
  'python-kernels'
)
optdepends=(
  'python-vllm-rocm-aiter-gfx90a-git: gfx90a-patched vLLM from source, local VLM engine'
  # The official python-onnxruntime-rocm pulls the official ROCm stack
  # (rocm-hip-sdk -> amdsmi), whose site-packages/amdsmi tree conflicts
  # with the one the python-rocm-gfx90a wheel layer installs — kept
  # optional so the wheel-layer install path stays dependency-clean.
  'python-onnxruntime-rocm: GPU ONNX backend (official ROCm stack; conflicts with the wheel amdsmi)'
)
provides=('mineru-rocm')
conflicts=('mineru-rocm')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel' 'git')
source=(
  "mineru-${pkgver}.tar.gz::https://github.com/opendatalab/MinerU/archive/refs/tags/${_tag}.tar.gz"
  gfx90a-mineru-usage.md
)
sha512sums=('3101e3e64a2dd9fef166646a211d018a0022331e405dd179cab1e40dcb65eb1a500cdb592bfe81c358e1aa84891799d0f2ff809b41faafdc6ebbf63fbd0c7c65'
            '6ea7593df858a1e332332d44267daaa3db27dfbe6bd4c29bcef2e2fea97163f79612228b152b5590069de16828e36bc53eb523959d93bf6f48d96eace0b361be')

build() {
  cd "${_pkgname}-${_tag}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_pkgname}-${_tag}"
  python -m installer --destdir="$pkgdir" dist/*.whl

  # MinerU's custom license (Apache-2.0 + additional terms).
  install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"

  # gfx90a usage notes (install, local vLLM, version-compat warning).
  install -Dm644 "$srcdir/gfx90a-mineru-usage.md" \
    "$pkgdir/usr/share/doc/$pkgname/gfx90a-mineru-usage.md"
}
