# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rew-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Rewrite file system paths with patterns, plus batch copy and move tools"
arch=('x86_64' 'aarch64')
url="https://github.com/jpikl/rew"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/jpikl/rew/v${pkgver}/LICENSE.md")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rew-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rew-${pkgver}-linux-arm64.tar.gz")
sha256sums=('ef613d691ed909511e7cb1c365271b0513d70419f88f9e46dc70d30262ddb457')
sha256sums_x86_64=('a61ebdb696c7bb4b324685b96bd28f8ba1b8bb70c3688086324ed968f3a8ad85')
sha256sums_aarch64=('b9b647a7e18cdaea44a6b69a609ac74c53419c7b62150a9b84ad970b153b1a00')

package() {
  install -Dm755 "rew" "${pkgdir}/usr/bin/rew"
  install -Dm755 "cpb" "${pkgdir}/usr/bin/cpb"
  install -Dm755 "mvb" "${pkgdir}/usr/bin/mvb"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
