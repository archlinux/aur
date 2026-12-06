# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tatayoyoh-deezer-tui-bin
pkgver=1.22.0
pkgrel=1
pkgdesc="Deezer music TUI with included background player"
arch=('x86_64' 'aarch64')
url="https://github.com/Tatayoyoh/deezer-tui"
license=('WTFPL')
depends=('alsa-lib' 'glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/deezer-tui-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/deezer-tui-linux-aarch64")
sha256sums_x86_64=('2b21f8828e9ab0440fc810aaf327d89dab91e91a4d5cc5a2ebbf0615469ac647')
sha256sums_aarch64=('91f9aef1e97f3036d9999bc7d9cd6d0c3302956f04aa58b612e388fb0ccd6db5')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/deezer-tui"
}
