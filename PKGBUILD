# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=hypr-recover-git
_pkgname=hypr-recover
pkgver=0.1.0_r1_g286e41e
pkgrel=1
pkgdesc='Recover Hyprland from safe mode after a crash and restart crashed apps (git version)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/hypr-recover'
license=('GPL-3.0-or-later')
depends=(
  'glibc'
  'hyprland'
  'libgcc'
)
makedepends=('cargo' 'git')
optdepends=(
  'libnotify: desktop notification when something could not be recovered'
  'uwsm: start apps in systemd units of their own'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
# Cargo strips the release build, so a debug package would be empty.
options=('!debug')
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
  cargo build --frozen --release
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd "$_pkgname"
  make PREFIX=/usr DESTDIR="$pkgdir" install
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
