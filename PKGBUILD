# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=localsend-gtk-git
_pkgname=localsend-gtk
pkgver=1.19.2_r1_ga568ade
pkgrel=1
pkgdesc='Share files to nearby devices, GTK 4 rewrite of the LocalSend desktop app (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/TheElevatedOne/localsend-gtk'
license=('Apache-2.0')
depends=(
  'gcc-libs'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'graphene'
  'gtk4'
  'hicolor-icon-theme'
)
makedepends=('cargo' 'git')
provides=("$_pkgname" 'localsend')
conflicts=("$_pkgname" 'localsend')
# ring's C and assembly objects do not link with makepkg's LTO flags.
options=('!lto')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  (
    # Own release tags have no "v"; the v* tags are upstream LocalSend's.
    set -o pipefail
    git describe --long --tags --abbrev=7 --match '[0-9]*' 2>/dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/_/g' ||
      printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  )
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
  cargo build --frozen --release --package localsend-gtk
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release --package localsend-gtk
}

package() {
  cd "$_pkgname"
  packaging/install.sh target/release/localsend "$pkgdir/usr"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
