# Maintainer: bakatrouble <bakatrouble@gmail.com>
pkgname=bakajiten-git
_pkgname=bakajiten
pkgver=0.5.0.r0.g0000000
pkgrel=1
pkgdesc='Japanese dictionary with handwriting recognition (latest master)'
arch=('x86_64' 'aarch64')
url="https://github.com/bakatrouble/$_pkgname"
license=('MIT')
depends=('wayland' 'libxkbcommon' 'libx11' 'vulkan-icd-loader' 'hicolor-icon-theme')
makedepends=('git' 'rust')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!lto' '!debug')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --match 'desktop-v*' \
    | sed 's/^desktop-v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_pkgname"
  export CARGO_HOME="$srcdir/cargo-home"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  # Isolated cargo home and target dir inside srcdir.
  export CARGO_HOME="$srcdir/cargo-home"
  export CARGO_TARGET_DIR="$srcdir/target"
  unset SOURCE_DATE_EPOCH
  cd "$_pkgname"
  cargo build --release --frozen -p bakajiten-iced
}

package() {
  cd "$_pkgname"
  install -Dm755 "$srcdir/target/release/bakajiten-iced" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 frontends/iced/packaging/archlinux/bakajiten.desktop "$pkgdir/usr/share/applications/$_pkgname.desktop"
  install -Dm644 frontends/iced/packaging/archlinux/bakajiten.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_pkgname.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
