# Maintainer: xxnuo <alexcheery5@gmail.com>

pkgname=lfc
pkgver=0.9.7
pkgrel=5
_tag=0.9.7-4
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
  'f1c933451121c2e851b4fefef31d61e92a0e521619535e007158c2013fa9566d'
)
sha256sums_aarch64=(
  '79e5c9c900aebcfab8588e81f785ed9e0fa490cd88638bc92f71727343b45080'
)

package() {
  install -dm755 "${pkgdir}/usr/lib/lfc" "${pkgdir}/usr/bin"
  cp -a "${srcdir}/usr/share/lfc/." "${pkgdir}/usr/lib/lfc/"
  chmod -R u=rwX,go=rX "${pkgdir}/usr/lib/lfc"
  ln -s /usr/lib/lfc/lfc "${pkgdir}/usr/bin/lfc"

  install -Dm644 "${srcdir}/usr/share/applications/com.lfc.desktop" "${pkgdir}/usr/share/applications/com.lfc.desktop"
  install -Dm644 "${srcdir}/usr/share/pixmaps/lfc.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/lfc.png"
}
