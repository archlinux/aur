# Maintainer: Filipe Verri <filipeverri@gmail.com>
pkgname=cosmic-ext-applet-container-manager-git
_pkgname=${pkgname%-git}
pkgver=1.12.0.r11.gbc6b927
pkgrel=1
pkgdesc="COSMIC™ panel applet for managing Docker and Podman containers"
arch=('x86_64')
url="https://github.com/cosmic-ext-orbit/cosmic-ext-applet-container-manager"
license=('GPL-3.0-only')
depends=(
  'cosmic-applets'
  'libxkbcommon'
)
makedepends=(
  'cargo'
  'git'
  'just'
)
optdepends=(
  'docker: manage Docker containers'
  'podman: manage Podman containers'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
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
  just build-release --frozen
}

package() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  just rootdir="$pkgdir" install
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
