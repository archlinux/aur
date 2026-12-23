# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sonoscli-bin
pkgver=0.4.4
pkgrel=1
pkgdesc="Control Sonos speakers from your terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/steipete/sonoscli"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/steipete/sonoscli/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/sonoscli_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/sonoscli_${pkgver}_linux_arm64.tar.gz")
sha256sums=('14293556b79940745123d0160c71d27ed0e9fe9b8a848093f3ed78f4853caafe')
sha256sums_x86_64=('f293fb64ea984b38ee15e9ecca0fcce64a20d961ee11cc1622a856bb5dbc31a1')
sha256sums_aarch64=('de1f977a7bcb5a40fb72c9e82a3b8daeadb3d7c681f237f0c3f8b1a48f3d267a')

package() {
  install -Dm755 "./sonos" "${pkgdir}/usr/bin/sonos"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
