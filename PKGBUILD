# Maintainer: James McMahon
pkgname=tuigreet-conway
pkgver=0.11.2
pkgrel=2
pkgdesc="tuigreet with an animated Conway's Game of Life background"
arch=('x86_64')
url='https://github.com/ScottishTapWater/tuigreet-conway'
license=('GPL-3.0-only')
depends=('glibc' 'greetd' 'libgcc' 'systemd')
makedepends=('cargo' 'patch')
provides=('greetd-tuigreet' 'greetd-greeter' 'tuigreet')
conflicts=('greetd-tuigreet' 'tuigreet')
source=("tuigreet-$pkgver.tar.gz::https://github.com/tuigreet/tuigreet/archive/refs/tags/$pkgver.tar.gz"
        'conway.patch')
sha256sums=('e8b422ae7b32c3e82b2610664fea549b3148a7e661f4ae3b89b9a36eea1be8a9'
            'ddbf5f06f8cdb800307cec1b00725fc80796dd58523219cf0d71948fbae529fd')

prepare() {
  cd "$srcdir/tuigreet-$pkgver"
  patch -Np1 -i "$srcdir/conway.patch"
}

build() {
  cd "$srcdir/tuigreet-$pkgver"
  RUSTUP_TOOLCHAIN=stable cargo fetch --locked
  RUSTUP_TOOLCHAIN=stable cargo build --release --locked --offline -p tuigreet
}

check() {
  cd "$srcdir/tuigreet-$pkgver"
  RUSTUP_TOOLCHAIN=stable cargo test --locked --offline -p tuigreet -- --test-threads=1
}

package() {
  cd "$srcdir/tuigreet-$pkgver"
  install -Dm755 target/release/tuigreet "$pkgdir/usr/bin/tuigreet"
  install -Dm644 carbon-14.toml "$pkgdir/usr/share/tuigreet/carbon-14.toml"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
