# Maintainer: 0ldkettle <packages at noon-commander dot app>

# Rendered by packaging/aur/update.sh for release.yml (ADR 0090); edit this template, never the
# PKGBUILD in the AUR. pkgver() gives the version: update.sh pushes this PKGBUILD only when
# something else in it changed, with the pkgver of the build.

pkgname=noon-commander-git
_pkgname=noon-commander
pkgver=0.4.0.r0.g39e02fd
pkgrel=1
pkgdesc='Two-panel terminal file manager where SFTP hosts work just like the local disk (latest commit)'
arch=('x86_64' 'aarch64')
url='https://github.com/noon-commander/noon-commander'
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'openssh')
makedepends=('cargo' 'git')
optdepends=(
  'fd: find files by name (f f)'
  'ripgrep: search the text of files (f /)'
  'xdg-utils: open files in their applications (g x)'
  'zoxide: jump to frequent directories (g z)'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
# The release profile strips noc, which would leave a debug package empty. makepkg's LTO can break
# the link of crates with C code, such as BLAKE3 (Rust package guidelines); turning it off leaves
# the Rust code alone, since Cargo.toml asks rustc for LTO itself.
options=('!debug' '!lto')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p noc
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --workspace
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/noc -t "$pkgdir/usr/bin/"
}
