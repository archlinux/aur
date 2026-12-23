pkgname=python-pdf-inspector-git
pkgver=1.27.0.r10.gfb599f2
pkgrel=1
pkgdesc="Python bindings for fast PDF inspection, classification and text extraction (git version)"
arch=('x86_64')
url="https://github.com/firecrawl/pdf-inspector"
license=('MIT' 'BSD-3-Clause')
depends=('ca-certificates' 'gcc-libs' 'glibc' 'python')
makedepends=('git' 'cargo' 'python-build' 'python-installer' 'python-maturin')
optdepends=('libpdfium: PDF page rendering for OCR'
            'onnxruntime>=1.27.0: CPU OCR inference')
provides=("python-pdf-inspector=${pkgver}")
conflicts=('python-pdf-inspector' 'python-pdf-inspector-bin')
# The ring dependency cannot link with GCC LTO.
options=('!debug' '!lto')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd pdf-inspector
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

prepare() {
  cd pdf-inspector
  cargo fetch
}

build() {
  cd pdf-inspector
  CARGO_NET_OFFLINE=true python -m build --wheel --no-isolation \
    --config-setting="build-args=--locked --compatibility linux"
}

package() {
  cd pdf-inspector
  python -m installer --destdir="${pkgdir}" --prefix=/usr dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 external/bcmaps/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-bcmaps"
  install -Dm644 docs/ocr-runtime.md "${pkgdir}/usr/share/doc/${pkgname}/ocr-runtime.md"
}
