# Maintainer: Popolon <popolon (aL popolon d0t org>

pkgname=mapache
pkgver=2026.12.29a
pkgrel=1
pkgdesc="A desktop OpenStreetMap editor."
arch=($CARCH)
url="https://github.com/oxcar/mapache/"
license=('GPL-3.0-or-later')
provides=('mapache')
makedepends=('cargo' 'clang' 'rust')
depends=('gcc-libs' 'glibc')
conflicts=('mapache-git')
source=("https://github.com/oxcar/${pkgname}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('923cd927a174376cf0caf12760bc820d0682cfed93e8d9745301e4058801d64c')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/mapache" "$pkgdir/usr/bin/mapache"
  install -Dm755 "target/release/mapache-cli" "$pkgdir/usr/bin/mapache-cli"

  install -Dm644 "README.md" "$pkgdir/usr/share/doc/${pkgname}/README.md"
  cp -r docs/* "$pkgdir/usr/share/doc/${pkgname}/"

  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
}
