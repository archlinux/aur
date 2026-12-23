pkgname=python-pdf-inspector
pkgver=1.27.0
pkgrel=2
pkgdesc="Python bindings for fast PDF inspection, classification and text extraction"
arch=('x86_64')
url="https://github.com/firecrawl/pdf-inspector"
license=('MIT' 'BSD-3-Clause')
depends=('ca-certificates' 'gcc-libs' 'glibc' 'python')
makedepends=('cargo' 'python-build' 'python-installer' 'python-maturin')
optdepends=('libpdfium: PDF page rendering for OCR'
            'onnxruntime>=1.27.0: CPU OCR inference')
conflicts=('python-pdf-inspector-git' 'python-pdf-inspector-bin')
# The ring dependency cannot link with GCC LTO.
options=('!debug' '!lto')
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('ceb081c16094c462257676a63c6b7631c60b90e5aba691250ff117eda9fdbb06')

prepare() {
  cd "pdf-inspector-${pkgver}"
  cargo fetch
}

build() {
  cd "pdf-inspector-${pkgver}"
  CARGO_NET_OFFLINE=true python -m build --wheel --no-isolation \
    --config-setting="build-args=--locked --compatibility linux"
}

package() {
  cd "pdf-inspector-${pkgver}"
  python -m installer --destdir="${pkgdir}" --prefix=/usr dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 external/bcmaps/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-bcmaps"
  install -Dm644 docs/ocr-runtime.md "${pkgdir}/usr/share/doc/${pkgname}/ocr-runtime.md"
}
