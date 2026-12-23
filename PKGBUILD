pkgname=pdf-inspector-ocr
pkgver=1.27.0
pkgrel=2
pkgdesc="Fast PDF inspection, classification and text extraction (with OCR)"
arch=('x86_64')
url="https://github.com/firecrawl/pdf-inspector"
license=('MIT' 'BSD-3-Clause')
depends=('ca-certificates' 'gcc-libs' 'glibc' 'libpdfium' 'onnxruntime>=1.27.0')
makedepends=('cargo')
provides=("pdf-inspector=${pkgver}")
conflicts=('pdf-inspector' 'pdf-inspector-git' 'pdf-inspector-ocr-git')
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
  cargo build --release --locked --offline --features ocr --bin pdf2md --bin detect-pdf
}

package() {
  cd "pdf-inspector-${pkgver}"
  install -Dm755 target/release/pdf2md "${pkgdir}/usr/bin/pdf2md"
  install -Dm755 target/release/detect-pdf "${pkgdir}/usr/bin/detect-pdf"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 external/bcmaps/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-bcmaps"
  install -Dm644 docs/ocr-runtime.md "${pkgdir}/usr/share/doc/${pkgname}/ocr-runtime.md"
}
