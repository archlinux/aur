# Maintainer: xxnuo <alexcheery5@gmail.com>

pkgname=lfc
pkgver=0.9.7
pkgrel=6
_tag=0.9.7-5
pkgdesc='A multi-platform proxy client based on the Concord core with LazyCat network support'
arch=('x86_64' 'aarch64')
url='https://github.com/xxnuo/lfc'
license=('GPL-3.0-or-later')
depends=(
  'at-spi2-core'
  'cairo'
  'fontconfig'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libepoxy'
  'libgcc'
  'libstdc++'
  'libx11'
  'pango'
  'wayland'
)
optdepends=(
  'polkit: for installing the privileged TUN helper service'
)
options=('!strip' '!debug')
install=lfc.install
source_x86_64=(
  "lfc-${_tag}-linux-amd64.rpm::${url}/releases/download/v${_tag}/lfc-${_tag}-linux-amd64.rpm"
)
source_aarch64=(
  "lfc-${_tag}-linux-arm64.rpm::${url}/releases/download/v${_tag}/lfc-${_tag}-linux-arm64.rpm"
)
sha256sums_x86_64=(
  '87e2b2015775ca232233fc2d23aad8806217080fc969e6e956eb61d2004727ef'
)
sha256sums_aarch64=(
  'eddacca7e8dc86c42377030fd295c8583cc1162ec6e8d14161623cd9d3ac997e'
)

package() {
  install -dm755 "${pkgdir}/usr/lib/lfc" "${pkgdir}/usr/bin"
  cp -a "${srcdir}/usr/share/lfc/." "${pkgdir}/usr/lib/lfc/"
  chmod -R u=rwX,go=rX "${pkgdir}/usr/lib/lfc"
  ln -s /usr/lib/lfc/lfc "${pkgdir}/usr/bin/lfc"

  install -Dm644 "${srcdir}/usr/share/applications/com.lfc.desktop" "${pkgdir}/usr/share/applications/com.lfc.desktop"
  install -Dm644 "${srcdir}/usr/share/pixmaps/lfc.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/lfc.png"
}
