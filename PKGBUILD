# Maintainer: Cleboost <clement.balarot@gmail.com>
# Contributor: missing-aur project <https://github.com/Cleboost/missing-aur>

pkgname=pdfcraft-nightly
pkgver=0.23.2_nightly.20261223.51282902020.1.g49dcfc2a199c
pkgrel=1
pkgdesc="An open-source PDF reader and editor written from scratch in pure Rust"
url="https://github.com/storytold/pdfcraft"
arch=("x86_64")
provides=("pdfcraft")
conflicts=("artcraft-pdfcraft-bin" "pdfcraft" "pdfcraft-bin" "pdfcraft-git" "pdfcraft-private-bin")
options=("!strip")
license=("Apache-2.0")

source=("pdfcraft-${pkgver}.tar.gz::https://github.com/storytold/pdfcraft/releases/download/v${pkgver/_/-}/pdfcraft-${pkgver/_/-}-linux-x86_64-nightly.tar.gz" "ai.storyteller.pdfcraft.desktop::https://raw.githubusercontent.com/storytold/pdfcraft/main/packaging/linux/ai.storyteller.pdfcraft.desktop")
sha256sums=('fd9294aa696f7e1d51838dd6f95f81be69c1697690a5d1bb10c03e7daee783ba'
            '467d7ada3228b439c16d012d82c2ecd1b52c133cf7cbde9a14a9ac91e01f4677')

package() {
  install -Dm755 "${srcdir}/pdfcraft" "${pkgdir}/opt/pdfcraft-nightly/pdfcraft"
  install -Dm755 "${srcdir}/pdfcraft-bin" "${pkgdir}/opt/pdfcraft-nightly/pdfcraft-bin"
  install -dm755 "${pkgdir}/usr/bin"
  ln -sf "/opt/pdfcraft-nightly/pdfcraft" "${pkgdir}/usr/bin/pdfcraft"
  install -Dm644 "${srcdir}/pdfcraft-nightly.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/ai.storyteller.pdfcraft.png"
  sed 's/^Name=PdfCraft$/Name=PdfCraft (Nightly)/' "${srcdir}/ai.storyteller.pdfcraft.desktop" | install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/ai.storyteller.pdfcraft.desktop"
  install -Dm644 "${srcdir}/LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}

