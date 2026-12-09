# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=herdr-auto-title-bin
pkgver=0.26.1
pkgrel=1
pkgdesc="Automatically name herdr tabs and panes from your current work"
arch=('x86_64' 'aarch64')
url="https://github.com/kryptamine/herdr-auto-title"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/kryptamine/herdr-auto-title/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/herdr-auto-title-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/herdr-auto-title-linux-arm64")
sha256sums=('6db43ac2a348403a4b2fdb31cb1ee4155f8d70aa08c5b34cc6c07b93d7d3f62b')
sha256sums_x86_64=('c46270b878d208a40fb7d2fabc8f1b3c336b09fa4a8879e3ab21d980199cf85f')
sha256sums_aarch64=('c9eaad81a3995ce18ad04d8db094b3a9b42701cb31a215aeb17eac8a58d402fe')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/herdr-auto-title"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
