# Maintainer: Jonathan Lahav <j.lahav@gmail.com>

pkgname=surd
pkgver=0.1.2
pkgrel=1
pkgdesc="Exact calculator with numbers of any size, for the desktop and the command line"
arch=('x86_64')
url="https://github.com/SoleSoul/surd"
license=('GPL-3.0-or-later')
depends=('gtk4' 'pango' 'glib2' 'gmp' 'mpfr' 'glibc' 'libgcc' 'hicolor-icon-theme')
makedepends=('cargo')
checkdepends=('desktop-file-utils')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('988c2de29a5d9428125b8f30b5ceb659a96d654adb70264b3fc04c46481b2c21')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen --features system-libs
}

check() {
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR=target
  desktop-file-validate data/io.github.solesoul.Surd.desktop
  cargo test --release --frozen --features system-libs
}

package() {
  cd "$pkgname-$pkgver"
  make install DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md docs/PROOF.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
