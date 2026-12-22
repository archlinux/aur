# Maintainer: Amin Vakil <info AT aminvakil DOT com>

pkgname=pi-env
pkgver=1.11.0
pkgrel=1
pkgdesc="Remote execution environment daemon for Pi"
arch=('x86_64' 'aarch64')
url="https://github.com/earendil-works/pi"
license=('MIT')
depends=('libgcc' 'glibc')
makedepends=('cargo')
# AWS-LC's C and assembly objects are linked by Rust, not GCC's LTO linker.
options=('!lto')
_commit=a48e3bd9583cabb001cdd41931571033be1d1f7c
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('5fb8ceca05daf7cf66cd6b9b7b732f0d61b9ad778468cd7bb70f6fee50e7e395')

prepare() {
  cd "pi-${_commit}/packages/env/daemon"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "pi-${_commit}/packages/env/daemon"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CARGO_PROFILE_RELEASE_STRIP=false
  cargo build --frozen --release --all-features
}

check() {
  cd "pi-${_commit}/packages/env/daemon"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --all-features
}

package() {
  cd "pi-${_commit}"

  install -Dm755 packages/env/daemon/target/release/pi-env "$pkgdir/usr/bin/pi-env"
  install -Dm644 packages/env/{README,CHANGELOG}.md -t "$pkgdir/usr/share/doc/$pkgname/"
  cp -r packages/env/docs "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
