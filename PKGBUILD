# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=getnote-cli-bin
pkgver=1.15.1
pkgrel=1
pkgdesc="Command-line client for the Get Notes app, for humans and AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/iswalle/getnote-cli"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/iswalle/getnote-cli/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/getnote-cli_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/getnote-cli_${pkgver}_linux_arm64.tar.gz")
sha256sums=('e4f2c00f20e17094a2de1e4a770cdd97068eb6d815abd3b98b376c383c75638d')
sha256sums_x86_64=('b6b85bda0422a170e2e2df02294ca1e9754f1910b92cafd111309a11a31acc66')
sha256sums_aarch64=('55cbb8d2fec4dd4b1ed4444bab0a35c7718181a5955c81548729bf3f7fbe923a')

package() {
  install -Dm755 "getnote" "${pkgdir}/usr/bin/getnote"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
