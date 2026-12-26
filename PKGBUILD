# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=fastembed
pkgname=python-fastembed
pkgver=0.10.0
pkgrel=2
pkgdesc="Fast, lightweight Python library for embedding generation using ONNX Runtime"
arch=('x86_64' 'aarch64')
url="https://github.com/qdrant/fastembed"
license=('Apache-2.0')
depends=(
  'python'
  'python-numpy'
  'python-onnxruntime'
  'python-tqdm'
  'python-requests'
  'python-tokenizers'
  'python-huggingface-hub'
  'python-loguru'
  'python-pillow'
  'python-mmh3'
  'python-py-rust-stemmers'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-uv-build'
)
provides=("python-fastembed=$pkgver")
conflicts=('python-fastembed')
source=("${_pkgname}-${pkgver}.tar.gz::https://github.com/qdrant/fastembed/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('f4a9da0d2d82a8c1e6cf7b00f21559750859d384dfaa407205dc5ee73bf03519')

build() {
  cd "${srcdir}/${_pkgname}-${pkgver}"
  # Upstream pins uv_build<0.14.0 while Arch ships python-uv-build 0.14.0, and
  # python-build aborts on the unmet pin even with --no-isolation. The backend
  # config is explicit ([tool.uv.build-backend] module-name/module-root), so
  # skip the check; the resulting wheel matches the PyPI one.
  python -m build --wheel --no-isolation --skip-dependency-check
}

package() {
  cd "${srcdir}/${_pkgname}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
}
