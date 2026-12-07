# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=getnote-cli-bin
pkgver=1.13.0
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
sha256sums_x86_64=('6abfb26f66065ef095efaf947935ebc8530847cc63d89e0d6ba80154bd2c0f87')
sha256sums_aarch64=('71aa8df6776d2a0c0c47d7c01d9c3424908948195c1a77eb8e4d21e0189ace8c')

package() {
  install -Dm755 "getnote" "${pkgdir}/usr/bin/getnote"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
