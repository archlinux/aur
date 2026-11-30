# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=brutespray-bin
pkgver=2.7.10
pkgrel=1
pkgdesc="Fast, multi-protocol credential brute-forcer"
arch=('x86_64' 'aarch64')
url="https://github.com/x90skysn3k/brutespray"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/brutespray_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/brutespray_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('0b02409e15ab2de69c8477e24cd131cd02aee8dea505e75a312aa046e79b7d50')
sha256sums_aarch64=('8bd8697dcd7767a201d6d3bcc16e089ad8db42303005c8292b91aa7e5c379ab6')

package() {
  install -Dm755 "brutespray" "${pkgdir}/usr/bin/brutespray"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
