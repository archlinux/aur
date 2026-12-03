# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=boxen-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Package network operating systems into containers"
arch=('x86_64' 'aarch64')
url="https://github.com/carlmontanari/boxen"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/boxen_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/boxen_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('5cabf91d901748d0f2df7b706154d0fac2f5fe8371d28c5db04fde34c543d3f5')
sha256sums_aarch64=('a20624250e89934743a11df8e031472ebb8df1d9bc0b2b62e3b257df33ae6379')

package() {
  install -Dm755 "boxen" "${pkgdir}/usr/bin/boxen"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
