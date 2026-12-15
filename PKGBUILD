# Maintainer: Sergius <sergius AT sarbs DOT xyz>

_pkgname=slock
pkgname=sarbs-slock-git
pkgver=2026.12.15.r8.gaebb0a3
pkgrel=1
pkgdesc="Einfache Bildschirmsperre für X11"
arch=('x86_64')
url="https://codeberg.org/Sergius/slock"
license=('MIT')
depends=('libx11' 'libxrandr' 'cairo' 'imlib2' 'libxcrypt')
makedepends=('git')
provides=("slock")
conflicts=("slock")
install="$pkgname.install"
backup=('etc/X11/xorg.conf.d/90-slock.conf')
source=("git+https://codeberg.org/Sergius/slock")
sha256sums=('SKIP')
options=(!debug)

pkgver() {
  cd "$_pkgname"
  printf "%s.r%s.g%s" "$(git log -1 --format=%cd --date=format:'%Y.%m.%d')" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$_pkgname"
  # Support CFLAGS, LDFLAGS, etc.
  sed -i 's/^CPPFLAGS =/CPPFLAGS +=/' config.mk
  sed -i 's/^CFLAGS =/CFLAGS +=/' config.mk
  sed -i 's/^LDFLAGS =/LDFLAGS +=/' config.mk
  # -s entfernen: makepkg strippt selbst und extrahiert sonst kein Debug-Split
  sed -i '/^LDFLAGS +=/s/-s //' config.mk
}

build() {
  cd "$_pkgname"
  make
}

package() {
  cd "$_pkgname"
  # make install legt auch 90-slock.conf (DontVTSwitch/DontZap) nach
  # $pkgdir/etc/X11/xorg.conf.d ab; Details erklärt die .install-Datei
  make PREFIX=/usr DESTDIR="$pkgdir" install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
