# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=statlite-bin
pkgver=0.9.1
pkgrel=1
pkgdesc="Lightweight self-hosted application monitoring for small servers"
arch=('x86_64' 'aarch64')
url="https://github.com/PVRLabs/statlite"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/statlite_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/statlite_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('42433d24405f2ceae2cacbff5adc3d42ddfa9d81ff9eebb5c1c10ea0944d9f1e')
sha256sums_aarch64=('5d6056abf0440eacf45b9dd58d82499de08f5a2fb54ee03c261442c2f8f751e7')

package() {
  install -Dm755 "statlite" "${pkgdir}/usr/bin/statlite"
  install -Dm644 "LICENSE-Chart.js.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-Orbitron.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
