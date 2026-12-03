# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=supercov-bin
pkgver=4.30.3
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
sha256sums_x86_64=('6759d0d1e9623ceababcb251d78e28b4b8939349532a15608ee8d9c8f15ec7b8')
sha256sums_aarch64=('44ce24815ba6ecf4e015f3089033625b6245f1734b1d0c9c0f2522bfa4d19c8b')

package() {
  install -Dm755 "package/bin/supercov" "${pkgdir}/usr/bin/supercov"
  install -Dm644 "package/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "package/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
