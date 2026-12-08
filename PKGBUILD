# Maintainer: Sebastian Meyer <aur@mailhell.seb7.de>

pkgname=zeek-term-git
pkgver=0.18.0.r0.g15e81a9
pkgrel=1
pkgdesc='Merge Zeek logs into a single time-sorted, colourised terminal view'
arch=('any')
url='https://github.com/stratosphereips/zeek-term'
license=('GPL-2.0-only')
depends=('python')
makedepends=('git')
source=("$pkgname::git+$url")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${pkgname}"
  (
    set -o pipefail
    git describe --long --tag --abbrev=7 2>/dev/null | sed 's/^v//g;s/\([^-]*-g\)/r\1/;s/-/./g' ||
      printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  )
}

package() {
  cd "$pkgname"
  install -Dm755 zeek-term.py "$pkgdir/usr/bin/zeek-term"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
