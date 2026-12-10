# Maintainer: lucas007 <lucaszhou007@163.com>

# MinerU is a pure-Python document parser (architecture-neutral variant).
# This -git package builds from the pinned upstream release tag; the tag
# determines the commit, so no separate _commit variable is needed. GPU
# acceleration is deliberately NOT baked into mineru itself: use an external
# vLLM server (see mineru-rocm-usage.md; the bundled doc covers a
# reference ROCm deployment and applies to any supported GPU).
pkgname=mineru-rocm
_pkgname=MinerU
_tag=mineru-4.4.1-released
pkgver=4.4.1
pkgrel=2
pkgdesc='Practical document parsing tool (PDF/OFD/EPUB/HTML/images to Markdown/JSON), arch-neutral ROCm stack'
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
  # Virtual meta package: satisfied by any python-pytorch-rocm-arch-bundle
  # implementation (e.g. python-pytorch-rocm-<arch> for your GPU).
  'python-pytorch-rocm-arch-bundle'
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
  'python-vllm-rocm-arch-bundle: local VLM engine'
  # The official python-onnxruntime-rocm pulls the official ROCm stack
  # (rocm-hip-sdk -> amdsmi), whose site-packages/amdsmi tree conflicts
  # with the one the python-rocm-gfx90a wheel layer installs — kept
  # optional so the wheel-layer install path stays dependency-clean.
  'python-onnxruntime-rocm: GPU ONNX backend (official ROCm stack; conflicts with the wheel amdsmi)'
)
# Same site-packages/mineru tree as the arch-bound variant.
conflicts=('mineru-rocm-gfx90a-git')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel' 'git')
source=(
  "mineru-${pkgver}.tar.gz::https://github.com/opendatalab/MinerU/archive/refs/tags/${_tag}.tar.gz"
  mineru-rocm-usage.md
)
sha512sums=('83575461e352a1be502df8578f3cf2c84027049c51b9efabf105c590542f49da2835b5c283e45a77c52366a7b6daef34e66328da692650c82e506362f508bb1b'
            'a1f30cae1ab9ecdcaa15d828a76f788bd3cd69991d9349f6e35c85592bf990a4f2138c71a3eac9c808306ec3bab55ced6c7037a2f4207b5498e195f0f61f721a')

build() {
  cd "${_pkgname}-${_tag}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_pkgname}-${_tag}"
  python -m installer --destdir="$pkgdir" dist/*.whl

  # MinerU's custom license (Apache-2.0 + additional terms).
  install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"

  # ROCm usage notes (install, local vLLM, version-compat warning); the
  # bundled doc covers a reference ROCm deployment for any supported GPU.
  install -Dm644 "$srcdir/mineru-rocm-usage.md" \
    "$pkgdir/usr/share/doc/$pkgname/mineru-rocm-usage.md"
}
