# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=cro2
pkgver=0.5.0
pkgrel=1
pkgdesc="A modern no-compromises PASC/MP1 encoder"
arch=('i686' 'x86_64')
url="https://cro2.dccmuseum.com/"
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
source=("$pkgname-$pkgver-src.zip::https://static.crates.io/crates/cro2/cro2-$pkgver.zip")
sha256sums=('3504d64198ffa819b9767ac486a58640fad1691f82c2c7c09b5c56bf4a1bb292')


prepare() {
  if [ ! -f "Cargo.lock" ]; then
    cargo generate-lockfile
  fi
  cargo fetch \
    --locked \
    --target host-tuple
}

package() {
  cargo install \
    --frozen \
    --no-track \
    --root "$pkgdir/usr" \
    --path .

  install -Dm644 "README.md" -t "$pkgdir/usr/share/doc/cro2"
  install -Dm644 "LICENSE" -t "$pkgdir/usr/share/licenses/cro2"
}
