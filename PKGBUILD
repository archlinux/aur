# Maintainer: lucas007 <lucaszhou007@163.com>

# MinerU is a pure-Python document parser. This -git package builds from the
# pinned upstream release tag; the tag determines the commit, so no separate
# _commit variable is needed. GPU acceleration is deliberately NOT baked into
# mineru itself: use an external vLLM server (see gfx90a-mineru-usage.md).
pkgname=mineru-rocm-gfx90a-git
_pkgname=MinerU
_tag=mineru-4.4.6-released
pkgver=4.4.6
pkgrel=10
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
  # ROCm inference for layout/table CV models. The official extra/amdsmi it
  # pulls transitively (rccl) is harmless: python-amdsmi lives in
  # /opt/amdsmi-py behind a .pth and shares no file with it.
  'python-onnxruntime-rocm'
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
)
provides=('mineru-rocm')
conflicts=('mineru-rocm')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel' 'git')
source=(
  "mineru-${pkgver}.tar.gz::https://github.com/opendatalab/MinerU/archive/refs/tags/${_tag}.tar.gz"
  gfx90a-mineru-usage.md
)
sha512sums=('a536778f1fe98332a84d2ff83b8d878ce5f397464601592a21e4b1ed63e7475bef430b756e7a716c32c695e6d362a50a15036ab378d34ffb2a416e91c03f9048'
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
