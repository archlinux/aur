# Maintainer: Ivan Potiienko <contact@xxanqw.pp.ua>
pkgname=waypin
pkgver=0.3.0
pkgrel=1
pkgdesc="A clipboard viewer for Wayland/X11 with GTK3, written in Rust"
arch=('x86_64')
url="https://github.com/komparator147477/waypin"
license=('GPL3')
depends=('gtk3' 'gdk-pixbuf2' 'gtk-layer-shell>=0.6' 'wl-clipboard')
makedepends=('cargo' 'git' 'make')
install="$pkgname.install"
optdepends=(
  'xclip: for X11 sessions'
  'xdg-desktop-portal: global shortcut on KDE Plasma, GNOME and other portal desktops'
)
# Update this immutable source revision when preparing the next package.
_commit=2737193c8c248280073b6bacf3e8fb0bd4ac877c
source=("$pkgname::git+https://github.com/komparator147477/waypin.git#commit=$_commit")
sha256sums=('SKIP')

build() {
  cd "$pkgname"
  make TARGET_DIR="$srcdir/target"
}

package() {
  cd "$pkgname"
  make install DESTDIR="$pkgdir" PREFIX=/usr TARGET_DIR="$srcdir/target"
}
