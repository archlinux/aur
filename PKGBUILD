# Maintainer: Aron Kylebäck <aron@kyleback.com>
pkgname=smhibar-git
pkgver=0.2.0.r8.9d5b71a
pkgrel=1
pkgdesc="Waybar weather module for Sweden using SMHI"
arch=('x86_64')
url="https://github.com/Collbrothers/SMHIbar"
license=('MIT')
depends=('gcc-libs' 'glibc' 'waybar' 'ttf-weather-icons')
makedepends=('cargo' 'git')
provides=('smhibar')
conflicts=('smhibar')
source=("$pkgname::git+$url")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  printf "%s.r%s.%s" \
    "$(grep -m1 '^version' Cargo.toml | cut -d'"' -f2)" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$pkgname"
  install -Dm755 target/release/smhibar "$pkgdir/usr/bin/smhibar"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
