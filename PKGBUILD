# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=portato-bin
pkgver=1.15.1
pkgrel=1
pkgdesc="SSH port-forwarding manager with a TUI"
arch=('x86_64' 'aarch64')
url="https://github.com/portuber/portato"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/portato_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/portato_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('89b2bf41bd40758dc1a60b1fec3e81ddac541db4c348e8fc8fc532b5e6faf4a4')
sha256sums_aarch64=('3ad17803436326069e279218e290b9acfd1ffe36c4a9cba09608f6f1be415404')

package() {
  install -Dm755 "portato" "${pkgdir}/usr/bin/portato"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
