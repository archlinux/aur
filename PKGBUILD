# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=opensave-bin
pkgver=2.5.0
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
sha256sums=('fb7fe6dc0a8ff110a5da8e8c06dab2faa4dea4a4d73f40bf85256bfc956066cc')
sha256sums_x86_64=('9d6053c9abdfb094a8b10b403cbd9e9bb8884a8841f25d02f1a83795ed8f30e3')
sha256sums_aarch64=('a4b7eb40f487833dda031577fc2ce1036f175e019814740eadd0160137fe5238')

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
