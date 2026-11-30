# Maintainer: Philippe Proulx <eeppeliteloop@gmail.com>
pkgname=jome
pkgver=1.6.0
pkgrel=1
pkgdesc='Keyboard centric emoji picker desktop application'
arch=(i686 x86_64)
url=https://github.com/eepp/jome
license=(MIT)
depends=(qt6-base fmt)
makedepends=(qt6-base fmt 'cmake>=3.24.0' nlohmann-json)
optdepends=('qt6-wayland: native Wayland support'
            'wl-clipboard: copy to the clipboard with `-b` (Wayland)'
            'xclip: copy to the clipboard with `-b` (X11)')
source=(https://github.com/eepp/jome/releases/download/v$pkgver/jome-$pkgver.tar.gz)
sha1sums=(efe5aa70a27c631b5aceaa572a4e4b35472dcb94)

build() {
  cmake -S "$srcdir/$pkgname-$pkgver" -B build \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -vDm644 -t "$pkgdir/usr/share/licenses/$pkgname" "$srcdir/$pkgname-$pkgver/LICENSE"
}
