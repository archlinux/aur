# Maintainer: Shashoto Nur <shashoto.nur@proton.me>

pkgname=kreuzer
pkgver=0.8.0
pkgrel=1
pkgdesc='Full-screen terminal tracker for income, expenses and budgets'
arch=('any')
url='https://github.com/shashotoNur/kreuzer'
license=('GPL-3.0-or-later')
depends=('bash>=4.4' 'gawk' 'coreutils' 'util-linux' 'findutils' 'grep' 'tar')
optdepends=('gocryptfs: encrypt the data at rest' 'fuse3: needed by gocryptfs')
checkdepends=('bats')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# Placeholder: replaced by `updpkgsums` once the v$pkgver tag is pushed.
sha256sums=('379ff870e636be387ce7d61ea2f34fbf600584313de67d9cae195628c200a4b4')

check() {
  cd "$pkgname-$pkgver"
  make test
}

package() {
  cd "$pkgname-$pkgver"
  # The man page is generated and committed. Fail loudly if it is missing,
  # because `make install` would otherwise skip it silently.
  test -f man/kreuzer.1
  make DESTDIR="$pkgdir" PREFIX=/usr install
}
