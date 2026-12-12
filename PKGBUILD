# Maintainer: lucas007 <lucaszhou007@163.com>

# MinerU is a pure-Python document parser (architecture-neutral variant).
# This -git package builds from the pinned upstream release tag; the tag
# determines the commit, so no separate _commit variable is needed. GPU
# acceleration is deliberately NOT baked into mineru itself: use an external
# vLLM server (see mineru-rocm-usage.md; the bundled doc covers a
# reference ROCm deployment and applies to any supported GPU).
pkgname=mineru-rocm
_pkgname=MinerU
_tag=mineru-4.4.4-released
pkgver=4.4.4
pkgrel=6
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
  # ROCm inference for layout/table CV models. The official amdsmi it
  # pulls transitively (rccl) is satisfied in the build chroot by the
  # injected rocm-gfx90a-bin, which provides amdsmi without shipping the
  # site-packages/amdsmi tree that python-rocm-gfx* owns.
  'python-onnxruntime-rocm'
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
)
# Same site-packages/mineru tree as the arch-bound variant.
conflicts=('mineru-rocm-gfx90a-git')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel' 'git')
source=(
  "mineru-${pkgver}.tar.gz::https://github.com/opendatalab/MinerU/archive/refs/tags/${_tag}.tar.gz"
  mineru-rocm-usage.md
)
sha512sums=('1a721b5379d3a503e7124da2ecda4ddf329933d4288a8037365467d76bf52c7e9f7fc4faaa78b8516f481393b684d8249a366b884a604f6d1039b1add0677ab0'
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
