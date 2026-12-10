# Maintainer: Marat Bakeev <hawara at gmail dot com>
# AUR recipe: the release recipe (packaging/PKGBUILD), built from the tagged GitHub
# archive instead of a release export.
pkgname=omarchy-himmelblau
pkgver=0.7.2
pkgrel=1
_commit=9e7732a99b16956814b6105d14de9e02b7158ac4
pkgdesc='Experimental explicit Omarchy companion for an existing Himmelblau installation'
arch=('x86_64')
url='https://github.com/9spokes-oss/omarchy-himmelblau'
license=('MIT')
# Unlike the release recipe, no 'omarchy' dependency: that package is only in
# Omarchy's own repository, not Arch's or the AUR. setup refuses to run without
# Omarchy's lock source, and doctor reports it missing.
depends=('himmelblau>=4.0.8' 'python' 'patch' 'pam')
makedepends=('make' 'git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7ea7f317634c6651f974834c74fdc200f66f25c63d65ef4b3f5e867e5a8d4a8c')

prepare() {
  # The tag must still point at the commit this recipe was reviewed against.
  local _actual
  _actual=$(gzip -dc "$srcdir/$pkgname-$pkgver.tar.gz" | git get-tar-commit-id)
  [[ $_actual == "$_commit" ]] || { error "Release archive is commit $_actual, expected $_commit"; return 1; }
}

build() {
  local _repo="$srcdir/$pkgname-$pkgver"
  make -B -C "$_repo" build/pin-change
}

package() {
  local _repo="$srcdir/$pkgname-$pkgver"
  make -C "$_repo" DESTDIR="$pkgdir" install
  install -Dm644 "$_repo/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
