# Maintainer: Jonathan Lahav <j.lahav@gmail.com>

pkgname=surd
pkgver=0.1.0
pkgrel=1
pkgdesc="Exact calculator with numbers of any size, for the desktop and the command line"
arch=('x86_64')
url="https://github.com/SoleSoul/surd"
license=('GPL-3.0-or-later')
depends=('gtk4' 'pango' 'glib2' 'gmp' 'mpfr' 'glibc' 'libgcc' 'hicolor-icon-theme')
makedepends=('cargo')
checkdepends=('desktop-file-utils')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ddec032e2f84ba9c09ee1629f806a1a3535e884d7b27d71764b42115adf271ba')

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
