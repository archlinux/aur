# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=supercov-bin
pkgver=5.1.0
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
sha256sums_x86_64=('ae273e75fe7c74939e1cdd8a0a19963707bfa78be32c5e108b633bb51734631a')
sha256sums_aarch64=('beea2e3864e1f8ce0e3480c6df6633f13c084c6e131abbe780ed6a248089f1e6')

package() {
  install -Dm755 "package/bin/supercov" "${pkgdir}/usr/bin/supercov"
  install -Dm644 "package/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "package/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
