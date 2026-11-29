# Maintainer: Bink
pkgname=memerist
pkgver=2.6.2
pkgrel=1
pkgdesc="A simple and modern meme editor"
arch=('x86_64' 'aarch64')
url="https://github.com/vani-tty1/memerist"
license=('GPL-3.0-or-later')
depends=(
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'gtk4'
  'imagemagick'
  'libadwaita'
  'libepoxy'
  'pango'
)
makedepends=(
  'blueprint-compiler'
  'meson'
  'ninja'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('9b92ca5a9aecf08887bb7234b271402217fa8a7dc71864572e7b4cca762820ed28e872cbf01eb0ff26b85c0bd397297706e1b5a201cef2e7cbded1af271393f4')

build() {
  cd "${pkgname}-${pkgver}" || exit
  meson setup build \
    --prefix=/usr \
    --buildtype=release \
    --wrap-mode=nodownload
  meson compile -C build
}

package() {
  cd "${pkgname}-${pkgver}" || exit
  meson install -C build --destdir="${pkgdir}"
}
