# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gately-bin
pkgver=0.7.5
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
sha256sums_x86_64=('a6d00e7125bb26b1b75e546697ec5810d66b20391b25ef388e25fbd6408b8ada')
sha256sums_aarch64=('97a5cf4a9db2fa990a0b4bd9b27d45b33738267985cbfa140cee9e7500772539')

package() {
  install -Dm755 "gately" "${pkgdir}/usr/bin/gately"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
