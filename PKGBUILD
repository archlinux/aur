# Maintainer: Sebastian Meyer <aur@mailhell.seb7.de>

pkgname=zeek-summarizer-git
pkgver=0.17.0.r0.g2b24d0f
pkgrel=1
pkgdesc='Summarize a directory of Zeek logs into per-host text, JSON or HTML reports'
arch=('any')
url='https://github.com/stratosphereips/zeek-summarizer'
license=('GPL-2.0-only')
depends=('python' 'python-rich' 'python-tabulate')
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
  install -Dm755 zeek-summarizer.py "$pkgdir/usr/bin/zeek-summarizer"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
