# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gately-bin
pkgver=0.8.1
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
sha256sums_x86_64=('974b59c832676bdf88a8e0fc0024e1751b7efb057b253ca226cae0249cfcf8bf')
sha256sums_aarch64=('75f9ed9ac685b25bcf37e64c7e7b3bc0d6fce8ac0b75b2aa06f1ae05f69248a2')

package() {
  install -Dm755 "gately" "${pkgdir}/usr/bin/gately"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
