# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=firecrest
_app_id="org.airvpn.$pkgname"
pkgver=0.1.0
pkgrel=1
pkgdesc="Graphical client of the AirVPN Suite's Bluetit daemon"
arch=('x86_64' 'aarch64')
url="https://airvpn.org/linux/firecrest"
license=('GPL-3.0-or-later')
depends=(
  'bluetit'
  'gtk4'
)
makedepends=('cargo')
checkdepends=('desktop-file-utils')
install="$pkgname.install"
source=("https://gitlab.com/AirVPN/Firecrest/-/archive/$pkgver/Firecrest-$pkgver.tar.gz")
sha256sums=('43ad1d592c1287bba1842760e092b211ceb4375bac56da4799ae9f68518b6392')

prepare() {
  cd "Firecrest-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "Firecrest-$pkgver"
  CFLAGS+=" -ffat-lto-objects"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "Firecrest-$pkgver"
  desktop-file-validate "data/${_app_id}.desktop"
}

package() {
  cd "Firecrest-$pkgver"
  install -Dm755 "target/release/$pkgname" -t "$pkgdir/usr/bin/"
  install -Dm644 "data/${_app_id}.desktop" -t \
    "$pkgdir/usr/share/applications/"
  install -Dm644 "data/icons/scalable/apps/${_app_id}.svg" -t \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 assets/icons/*.svg -t \
    "$pkgdir/usr/share/icons/hicolor/scalable/status/"
}
