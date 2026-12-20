# Maintainer: Alfonso de la Guardia Reyes <alfonsodg@users.noreply.github.com>
pkgname=webdex-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Router that picks the lightest headless browser engine for each page, under a memory cap"
arch=('x86_64')
url="https://github.com/alfonsodg/webdex"
license=('MIT')
provides=('webdex')
conflicts=('webdex')
options=('!strip')
source=("https://github.com/alfonsodg/webdex/releases/download/v${pkgver}/webdex-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
sha256sums=('4f8a8170a88e9bbcd797a903115f729905da7cd1f711f24d117d3d7e7b342851')

package() {
  cd "${srcdir}/webdex-${pkgver}-x86_64-unknown-linux-musl"
  install -Dm755 webdex "${pkgdir}/usr/bin/webdex"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
