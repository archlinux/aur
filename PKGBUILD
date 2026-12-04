# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gately-bin
pkgver=0.7.4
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
sha256sums_x86_64=('611f91cb942bce274a850ddfdd2b274f73e396415ca0fcc2803c6b4a1fbf6bea')
sha256sums_aarch64=('9601fca3a834f0f290141009bb8595ffb371029439c4d2a39b0775c0cd99c643')

package() {
  install -Dm755 "gately" "${pkgdir}/usr/bin/gately"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
