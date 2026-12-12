# Maintainer: levinion <levinnion@gmail.com>
pkgname=fzfmenu-git
pkgver=r54.3adc2d4
pkgrel=1
pkgdesc="An application launcher based on fzf"
url="https://github.com/levinion/fzfmenu"
arch=('x86_64')
license=('GPL-3.0-only')
depends=('fzf')
makedepends=('cargo' 'git')
provides=('fzfmenu')
conflicts=('fzfmenu')
source=("git+https://github.com/levinion/fzfmenu.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/fzfmenu"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$srcdir/fzfmenu"
  cargo build --release --locked
}

package() {
  cd "$srcdir/fzfmenu"
  install -Dm755 "target/release/fzfmenu" "$pkgdir/usr/bin/fzfmenu"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
