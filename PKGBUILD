# Maintainer: AuthenticSm1les <khidarlaminehamdi@gmail.com>
pkgname=cosmic-ext-tasks
pkgver=0.4.2
pkgrel=1
pkgdesc="A simple task management application for the COSMIC desktop"
arch=('x86_64' 'aarch64')
url="https://github.com/cosmic-ext-orbit/cosmic-ext-tasks"
license=('GPL-3.0-only')
depends=(
  'hicolor-icon-theme'
  'libxkbcommon'
)
makedepends=(
  'cargo'
  'git'
  'just'
)
checkdepends=(
  'appstream'
  'desktop-file-utils'
)
provides=('tasks')
conflicts=(
  'tasks'
  'tasks-git'
  'cosmic-tasks'
  'cosmic-tasks-git'
  'cosmic-ext-tasks-git'
)
replaces=('tasks')
source=("git+${url}.git#tag=$pkgver")
sha256sums=('SKIP')

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  # Upstream's Cargo.lock still records the workspace package at the previous
  # version, so `cargo fetch --locked` refuses to run. Fix up that entry only.
  sed -i '/^name = "tasks"$/{n;s/^version = ".*"$/version = "'"$pkgver"'"/}' Cargo.lock
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname"
  CFLAGS+=" -ffat-lto-objects"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  just build-release --frozen
}

check() {
  cd "$pkgname"
  appstreamcli validate --no-net "resources/app.metainfo.xml"
  desktop-file-validate "resources/app.desktop"
}

package() {
  cd "$pkgname"
  just rootdir="$pkgdir" install
}
