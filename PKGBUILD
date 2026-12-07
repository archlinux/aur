# Maintainer: asafelobotomy
# uQ's own icon packs: uQ Ring, uQ Island and uQ Line, each drawn in every uQ theme's colours.
# uQ picks the folder for the active theme (uQ 0.3.84+). Built from the uq release tarball by
# art/ (scripts/build-icon-pack.sh); bump _uqtag to the release whose art/ changed.
pkgname=uq-icons
pkgver=1.0.0
_uqtag=0.3.84
pkgrel=1
pkgdesc="uQ's own icon packs (Ring, Island, Line) in every uQ theme's colours"
arch=(any)
url="https://github.com/asafelobotomy/uq"
license=(CC0-1.0)
makedepends=(python)
source=("uq-$_uqtag.tar.gz::https://github.com/asafelobotomy/uq/archive/refs/tags/v$_uqtag.tar.gz")
sha256sums=('f76915c8cafe8c6c40159bdb7e34fe04a993acf1c09d8907b93ec7cad8db404c')

build() {
  cd "uq-$_uqtag"
  rm -rf "$srcdir/out"
  scripts/build-icon-pack.sh "$pkgver" "$srcdir/out" >/dev/null
}

package() {
  install -d "$pkgdir/usr/share/icons"
  tar -xf "$srcdir/out/uq-icons-$pkgver.tar" -C "$srcdir/out"
  local root="$srcdir/out/uq-icons-$pkgver"
  install -Dm644 "$root/COPYING" "$pkgdir/usr/share/licenses/$pkgname/COPYING"
  rm "$root/COPYING"
  cp -a --no-preserve=ownership "$root/." "$pkgdir/usr/share/icons/"
  find "$pkgdir/usr/share/icons" -type d -exec chmod 755 {} +
  find "$pkgdir/usr/share/icons" -type f -exec chmod 644 {} +
}
