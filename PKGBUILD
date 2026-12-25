# Maintainer: Shashoto Nur <shashoto.nur@proton.me>

pkgname=kreuzer
pkgver=0.7.0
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
sha256sums=('66da68338a1e07f4179036768c86e26b7eabbdce63436fa092b8479214b56317')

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
