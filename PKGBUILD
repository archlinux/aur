# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=bulwark-git
_pkgname=bulwark
pkgver=0.1.0_r2_gafb9437
pkgrel=1
pkgdesc='Configuration tool for the GameSir G7 Pro controller, over its cable or 2.4 GHz dongle (git version)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/bulwark'
license=('GPL-3.0-only')
depends=(
  'cairo'
  'glib2'
  'glibc'
  'graphene'
  'gtk4'
  'hicolor-icon-theme'
  'libgcc'
  'libusb'
)
makedepends=(
  'cargo'
  'git'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
# The release profile has no debug information, so a debug package would be empty.
options=('!debug')
install="$_pkgname.install"
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --tags --long --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/_/g'
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --workspace
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release --workspace
}

package() {
  cd "$_pkgname"
  CARGO_TARGET_DIR=target packaging/install.sh "$pkgdir"
  mv "$pkgdir/usr/share/licenses/$_pkgname" "$pkgdir/usr/share/licenses/$pkgname"
}
