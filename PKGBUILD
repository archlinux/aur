# Maintainer: Marat Bakeev <hawara at gmail dot com>
# AUR recipe: the release recipe (packaging/PKGBUILD), built from the tagged GitHub
# archive instead of a release export.
pkgname=omarchy-himmelblau
pkgver=0.8.0
pkgrel=1
_commit=64aad523d8a6776234c02e44f77e42326f871235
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
sha256sums=('bd8deebe4f8658ed727054f4d81b5a4bc05bb9a93d7f60f1ec4979a3a3985ff6')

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
