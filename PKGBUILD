# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=supercov-bin
pkgver=4.32.0
pkgrel=1
pkgdesc="Code coverage for AI coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/supercorp-ai/supercov"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tgz::${_dl}/supercov-cli-linux-x64-gnu-${pkgver}.tgz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tgz::${_dl}/supercov-cli-linux-arm64-gnu-${pkgver}.tgz")
sha256sums_x86_64=('e654e604230d19cec34014125ac03263c5680789555e5a3801e1455c588966de')
sha256sums_aarch64=('9d4f44873519024044d1443c1959e2f2a85a1b4f5535655c49188479646a4563')

package() {
  install -Dm755 "package/bin/supercov" "${pkgdir}/usr/bin/supercov"
  install -Dm644 "package/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "package/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
