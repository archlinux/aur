# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=sashiko
pkgver=0.9.10
pkgrel=1
pkgdesc="Agentic code review for the Linux kernel and other systems software"
arch=('x86_64' 'aarch64')
url="https://github.com/sashiko-dev/sashiko"
license=('Apache-2.0')
depends=('gcc-libs' 'glibc' 'git')
makedepends=('cargo' 'cmake' 'clang')
options=('!lto')
source=("https://github.com/sashiko-dev/sashiko/releases/download/v.$pkgver/sashiko-v.$pkgver-src.tar.gz")
sha256sums=('5d9696058508b61c118f06c56a238eb26346988b73febb0f9194389a3d5b1f28')

prepare() {
  cd "sashiko-v.$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "sashiko-v.$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --bin sashiko --bin sashiko-cli
}

check() {
  cd "sashiko-v.$pkgver"
  target/release/sashiko --help >/dev/null
}

package() {
  cd "sashiko-v.$pkgver"
  install -Dm755 target/release/sashiko target/release/sashiko-cli -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
