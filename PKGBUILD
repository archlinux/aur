# Maintainer: xxnuo <alexcheery5@gmail.com>

pkgname=lfc
pkgver=0.9.7
pkgrel=3
_tag=0.9.7-2
pkgdesc='A multi-platform proxy client based on the Concord core with LazyCat network support'
arch=('x86_64' 'aarch64')
url='https://github.com/xxnuo/FlClash'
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
  'd4f5d268429e3b1f273e73a5c05dd48f94ac9f490318f01387c38a185374f39c'
)
sha256sums_aarch64=(
  '273eb7fe9b3face7beaf97b1c109bc47bcfaf94f4e328e44561c68af83c983ac'
)

package() {
  install -dm755 "${pkgdir}/usr/lib/lfc" "${pkgdir}/usr/bin"
  cp -a "${srcdir}/usr/share/lfc/." "${pkgdir}/usr/lib/lfc/"
  chmod -R u=rwX,go=rX "${pkgdir}/usr/lib/lfc"
  ln -s /usr/lib/lfc/lfc "${pkgdir}/usr/bin/lfc"

  install -Dm644 "${srcdir}/usr/share/applications/com.lfc.desktop" "${pkgdir}/usr/share/applications/com.lfc.desktop"
  install -Dm644 "${srcdir}/usr/share/pixmaps/lfc.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/lfc.png"
}
