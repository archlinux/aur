# Maintainer: Popolon <popolon (aL popolon d0t org>

pkgname=mapache
pkgver=2026.12.3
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
sha256sums=('a037ad3491486283f54f5efc11a7568439ae23f0e2b2d0a675f9f05e151c0845')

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
