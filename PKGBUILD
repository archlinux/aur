# Maintainer: EnemyRPG <11476855+enemyrpg@users.noreply.github.com>

pkgname=flashburn
pkgver=0.1.0
pkgrel=1
pkgdesc="TUI disk image writer for USB sticks and SD cards with checksum verification and compressed image support, written in Rust"
arch=('x86_64')
url="https://github.com/enemyrpg/flashburn"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc')
makedepends=('cargo')
optdepends=('sudo: become root from inside the wizard when the drive needs it'
            'opendoas: alternative way to become root')
# The bundled liblzma is built as a static library; makepkg's LTO flags leave it
# without machine code, and the final link then fails with undefined symbols.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('362b4b3d17629734f4580eaf80a2da56d92641b41fced68790dd1a604f6467ac')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" -t "$pkgdir/usr/bin"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname"
}
