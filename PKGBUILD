pkgname=st-arabic-git
pkgver=0.9.3.r1201.g1e9f565
pkgrel=1
pkgdesc='The st terminal with joined, right to left Arabic'
arch=('x86_64' 'aarch64')
url='https://github.com/bilarabiya/st-arabic'
license=('MIT')
depends=('fontconfig' 'freetype2' 'fribidi' 'glibc' 'libx11' 'libxft' 'ncurses')
makedepends=('git')
optdepends=('gnu-free-fonts: a font with Arabic letters')
provides=('st')
conflicts=('st')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  printf '%s.r%s.g%s' "$(sed -n 's/^VERSION = //p' config.mk)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$pkgname"
  sed -i '/tic -sx/d' Makefile
  [[ ! -f $startdir/config.h ]] || cp "$startdir/config.h" .
}

build() {
  cd "$pkgname"
  make PREFIX=/usr
}

check() {
  cd "$pkgname"
  make test
}

package() {
  cd "$pkgname"
  make PREFIX=/usr DESTDIR="$pkgdir" install
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
