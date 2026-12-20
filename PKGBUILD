# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wait4it-bin
pkgver=17.1.4
pkgrel=1
pkgdesc="Wait until a port or service is ready"
arch=('x86_64' 'aarch64')
url="https://github.com/ph4r5h4d/wait4it"
license=('GPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/wait4it-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/wait4it-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('a965057bac21b37a233fc7e635f1938d77acaf4ceffb7a2fad1a1b044bb437d7')
sha256sums_aarch64=('4c587305c15c849220770e3ea7dc9093016fefd5bd46a34034862c3ff6706628')

package() {
  install -Dm755 "wait4it" "${pkgdir}/usr/bin/wait4it"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
