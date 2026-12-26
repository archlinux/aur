pkgname=dmenu-arabic-git
pkgver=5.4.r638.g3cce8e6
pkgrel=1
pkgdesc='dmenu that shows Arabic joined and in order, and finds a word however it was written'
arch=('x86_64' 'aarch64')
url='https://github.com/bilarabiya/dmenu-arabic'
license=('MIT')
depends=('fontconfig' 'freetype2' 'fribidi' 'glibc' 'harfbuzz' 'libx11' 'libxft' 'libxinerama' 'sh')
makedepends=('git')
optdepends=('ttf-dejavu: a font with Arabic letters')
provides=('dmenu')
conflicts=('dmenu')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  printf '%s.r%s.g%s' "$(sed -n 's/^VERSION = //p' config.mk)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$pkgname"
  {
    echo "CPPFLAGS += $CPPFLAGS"
    echo "CFLAGS += $CFLAGS"
    echo "LDFLAGS += $LDFLAGS"
  } >> config.mk
  [[ ! -f $startdir/config.h ]] || cp "$startdir/config.h" .
}

build() {
  cd "$pkgname"
  make PREFIX=/usr
}

package() {
  cd "$pkgname"
  make PREFIX=/usr DESTDIR="$pkgdir" install
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
