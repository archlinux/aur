# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=opensave-bin
pkgver=2.5.1
pkgrel=1
pkgdesc="Peer-to-peer game save sync"
arch=('x86_64' 'aarch64')
url="https://github.com/Liquid-co/OpenSave"
license=('MIT')
depends=('gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'libsoup3' 'webkit2gtk-4.1')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Liquid-co/OpenSave/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/opensave-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/opensave-linux-arm64.tar.gz")
sha256sums=('7c9961bd69294c9ce50227ca7f2141bfbd14eeb15dc600394fbc32b416e3531c')
sha256sums_x86_64=('0e52c0379353e596f25fe90bc51b92fab5da063727b59422c5219ef9d1bf4d74')
sha256sums_aarch64=('18cbd3c9be1d21be5d533ff5111e0829e33a4e89603c5f20f73e4c07205e0a13')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="opensave-linux" ;;
    aarch64) _dir="opensave-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/opensave-relay" "${pkgdir}/usr/bin/opensave-relay"
  install -Dm755 "${_dir}/opensave" "${pkgdir}/usr/bin/opensave"
  install -Dm755 "${_dir}/opensave-cli" "${pkgdir}/usr/bin/opensave-cli"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
