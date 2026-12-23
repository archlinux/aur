# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=swapmaid-git
_pkgname=swapmaid
pkgver=0.1.0_r1_g8efba65
pkgrel=1
pkgdesc='Move swap back into RAM, by hand or with a service once memory use has settled (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/TheElevatedOne/SwapMaid'
license=('GPL-3.0-or-later')
depends=('glibc')
makedepends=('git')
provides=("$_pkgname")
conflicts=("$_pkgname")
backup=('etc/swapmaid.conf')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --tags --long --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/_/g'
}

build() {
  cd "$_pkgname"
  make PREFIX=/usr VERSION="$pkgver"
}

check() {
  cd "$_pkgname"
  # Runs against made-up /proc files, never the real swap.
  make PREFIX=/usr VERSION="$pkgver" test
}

package() {
  cd "$_pkgname"
  make PREFIX=/usr VERSION="$pkgver" DESTDIR="$pkgdir" install
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
