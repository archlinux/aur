# Maintainer: 0ldkettle <packages at noon-commander dot app>

# Rendered by packaging/aur/update.sh for release.yml (ADR 0090); edit this template, never the
# PKGBUILD in the AUR.

pkgname=noon-commander
pkgver=0.4.0
pkgrel=1
pkgdesc='Two-panel terminal file manager where SFTP hosts work just like the local disk'
arch=('x86_64' 'aarch64')
url='https://github.com/noon-commander/noon-commander'
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'openssh')
makedepends=('cargo')
optdepends=(
  'fd: find files by name (f f)'
  'ripgrep: search the text of files (f /)'
  'xdg-utils: open files in their applications (g x)'
  'zoxide: jump to frequent directories (g z)'
)
# The release profile strips noc, which would leave a debug package empty. makepkg's LTO can break
# the link of crates with C code, such as BLAKE3 (Rust package guidelines); turning it off leaves
# the Rust code alone, since Cargo.toml asks rustc for LTO itself.
options=('!debug' '!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d87e3655abde2465bbadbec5e4273e0e6d40cbd1070a29d0a2caee6d747645bb')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p noc
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --workspace
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/noc -t "$pkgdir/usr/bin/"
}
