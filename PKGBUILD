#Maintainer: Carl Malmgren <callem217@gmail.com>
#Contributor: Julius Schumacher <juliusschumacher at gmail dot com>
pkgname=eterm8
pkgver=1.15
pkgrel=1
pkgdesc='Eterm8. IDE for educational purposes.'
arch=(x86_64)
url='https://gbgmv.se/studies.html'
license=('custom: commercial')

depends=(
  cairo
  fontconfig
  gdk-pixbuf2
  gtk3
  glib2
  hicolor-icon-theme
  libpng
  ncurses5-compat-libs
  libsm
  zstd
  libxxf86vm
  pango
  libgcc
)
options=('!strip' '!emptydirs')

source=(https://gbgmv.se/dl/linux/$pkgname\_$pkgver\_amd64.deb)
sha256sums=('7c6903a454c79f3ebf201fc8c4785ca7bc60b8e0177d8d1d783f2d4ccc9cfe95')

package() {

  tar -xJ -f data.tar.xz -C "${pkgdir}"

  install -D -m644 "${pkgdir}/usr/share/doc/eterm8/copyright" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
