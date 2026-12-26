# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gately-bin
pkgver=0.8.2
pkgrel=1
pkgdesc="Self-hosted gateway with reverse proxy, automatic HTTPS, DDNS, NAT traversal and WAF"
arch=('x86_64' 'aarch64')
url="https://github.com/wangwanjie/gately"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gately_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gately_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('eeb28b395974bb0ee7755893468e9938aacc88540a54383fa10d420cbca2e094')
sha256sums_aarch64=('40065e537584285dc9b9864de0139d148d6ccccd14f68bc1ca382177417847a5')

package() {
  install -Dm755 "gately" "${pkgdir}/usr/bin/gately"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
