# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sonoscli-bin
pkgver=0.4.0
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
sha256sums_x86_64=('ff5be49a6c401bb92d52ad1e4e123ad16f4be12ba4981b82fa8864ff2a317c43')
sha256sums_aarch64=('b9e59658505506e0dca8c31ce61a0c4b448dde6ea13b312a9f7b82abbe8a85d2')

package() {
  install -Dm755 "./sonos" "${pkgdir}/usr/bin/sonos"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
