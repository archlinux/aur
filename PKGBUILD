# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tatayoyoh-deezer-tui-bin
pkgver=2.0.0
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
sha256sums_x86_64=('0c52a2270582e7831465e474110d915e6744434b447b910b98fb8588f3a5741b')
sha256sums_aarch64=('7b09ff83b8c45c95565242fc7bcb3f145d660eae9bb7a85018c4e228c1a5c61f')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/deezer-tui"
}
