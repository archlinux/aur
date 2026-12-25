# Maintainer: Chistopher Snowhill <kode54@gmail.com>
# Contributor: Steffen Weber <-boenki-gmx-de->
# Contributor: schuay <jakob.gruber@gmail.com>
# Contributor: rennero <rennero@bastardi.net>

pkgname=hasciicam
pkgver=2.11.1
pkgrel=1
pkgdesc="Renders video input as ascii (to the terminal, textfile, or live webpage)"
url="http://dyne.org/hasciicam/"
depends=('sdl2' 'ncurses')
makedepends=('cmake' 'ninja')
arch=('i686' 'x86_64')
source=("https://github.com/dyne/${pkgname}/archive/refs/tags/v$pkgver.tar.gz")
md5sums=('24d432cecb88547cbca1867e34550751')
license=('GPL-2.0-or-later')

build() {
  cmake -B build -S "${pkgname}-$pkgver" -G Ninja \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_BUILD_TYPE=None
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
