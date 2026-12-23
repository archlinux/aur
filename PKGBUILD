pkgname=pdf-inspector
pkgver=1.27.0
pkgrel=2
pkgdesc="Fast PDF inspection, classification and text extraction"
arch=('x86_64')
url="https://github.com/firecrawl/pdf-inspector"
license=('MIT' 'BSD-3-Clause')
depends=('gcc-libs' 'glibc')
makedepends=('cargo')
conflicts=('pdf-inspector-git' 'pdf-inspector-ocr' 'pdf-inspector-ocr-git')
options=('!debug')
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('ceb081c16094c462257676a63c6b7631c60b90e5aba691250ff117eda9fdbb06')

prepare() {
  cd "${pkgname}-${pkgver}"
  cargo fetch
}

build() {
  cd "${pkgname}-${pkgver}"
  cargo build --release --locked --offline --bin pdf2md --bin detect-pdf
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 target/release/pdf2md "${pkgdir}/usr/bin/pdf2md"
  install -Dm755 target/release/detect-pdf "${pkgdir}/usr/bin/detect-pdf"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 external/bcmaps/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-bcmaps"
}
