# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sortie-bin
pkgver=1.33.0
pkgrel=1
pkgdesc="Turn tracker tickets into autonomous agent sessions"
arch=('x86_64' 'aarch64')
url="https://github.com/sortie-ai/sortie"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/sortie_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/sortie_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('68cae18eb6ff2be17fd3dfcda9cd2130c71a7d2a1db94a7fd9f3998dca7197db')
sha256sums_aarch64=('f21e3f12b1749e2fd70fe489ae20a97a626f9fc3cb0cd4bfb24f371412655ea0')

package() {
  install -Dm755 "sortie" "${pkgdir}/usr/bin/sortie"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
