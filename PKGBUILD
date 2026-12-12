pkgname=zeromouse-cursor-theme-git
pkgver=r1.0000000
pkgrel=1
pkgdesc='High-visibility neon XCursor theme for people with low vision'
arch=('any')
url='https://github.com/ZeroDot1/ZeroMouse'
license=('AGPL-3.0-or-later')
depends=()
makedepends=('git')
provides=('zeromouse-cursor-theme')
conflicts=('zeromouse-cursor-theme')
options=('!strip')
source=("git+https://github.com/ZeroDot1/ZeroMouse.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/ZeroMouse"
  git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

package() {
  install -dm755 "$pkgdir/usr/share/icons/ZeroMouse"
  cp -a --no-preserve=ownership "$srcdir/ZeroMouse/zeromouse/." "$pkgdir/usr/share/icons/ZeroMouse/"
  install -Dm644 "$srcdir/ZeroMouse/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/ZeroMouse/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/ZeroMouse/CHANGELOG.md" "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
}
