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
source=("git+$url.git"
        "$_pkgname.desktop"
        "$_pkgname.svg")
sha256sums=('SKIP'
            '9b72ae1ccfbd0ee3b648eeb074c3a446e11ad22619d7fbe75d1ecd331225d87d'
            '9cb0b503253c7c9a2e98eb956d1944e01cd4c7ff5d52993b7b7d80b09e0b0d43')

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
  install -Dm755 "$srcdir/target/release/bakajiten-iced" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "$srcdir/$_pkgname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
  install -Dm644 "$srcdir/$_pkgname.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_pkgname.svg"
  cd "$_pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
