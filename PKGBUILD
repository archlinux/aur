# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=quinjet-bin
pkgver=0.0.93
pkgrel=1
pkgdesc="Keyboard-first Git client for the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/pulkitxm/quinjet"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/pulkitxm/quinjet/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/quinjet-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/quinjet-linux-aarch64")
sha256sums=('edf3ac0c3211270c081f24a27b3569fcd8ff4002ba2a90bb9da8128ae84ca47d')
sha256sums_x86_64=('ac272cd04e83d0b14bfef31b520a7da59eba0bbad69ffabbe84480a28797683b')
sha256sums_aarch64=('5d97e4a795efd07849857fb1ea0501b886c2dc0fbb009678b7125c6c8887d929')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/quinjet"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
