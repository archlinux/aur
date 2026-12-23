pkgname=pdf-inspector-ocr-git
pkgver=1.27.0.r10.gfb599f2
pkgrel=1
pkgdesc="Fast PDF inspection, classification and text extraction (with OCR) (git version)"
arch=('x86_64')
url="https://github.com/firecrawl/pdf-inspector"
license=('MIT' 'BSD-3-Clause')
depends=('ca-certificates' 'gcc-libs' 'glibc' 'libpdfium' 'onnxruntime>=1.27.0')
makedepends=('git' 'cargo')
provides=("pdf-inspector=${pkgver}" "pdf-inspector-ocr=${pkgver}")
conflicts=('pdf-inspector' 'pdf-inspector-git' 'pdf-inspector-ocr')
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
  cargo build --release --locked --offline --features ocr --bin pdf2md --bin detect-pdf
}

package() {
  cd pdf-inspector
  install -Dm755 target/release/pdf2md "${pkgdir}/usr/bin/pdf2md"
  install -Dm755 target/release/detect-pdf "${pkgdir}/usr/bin/detect-pdf"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 external/bcmaps/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-bcmaps"
  install -Dm644 docs/ocr-runtime.md "${pkgdir}/usr/share/doc/${pkgname}/ocr-runtime.md"
}
