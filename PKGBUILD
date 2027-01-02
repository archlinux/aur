# Maintainer: MCB-SMART-BOY <177301053+MCB-SMART-BOY@users.noreply.github.com>
pkgname=mcb-todo
pkgver=0.9.0
pkgrel=1
pkgdesc='Local task storage and planning for mcb'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcb-todo'
license=('Apache-2.0')
depends=('mcb=0.10.0' 'glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.gz")
sha256sums=('0ef2e237f937429609de7fff89f252ffb3dc57b4f00a156aa34e425b05c76ecc')

build() {
  cd "$srcdir/$pkgname"
  unset CARGO_BUILD_TARGET
  export CARGO_TARGET_DIR="$PWD/target"
  cargo xtask build --release
}

check() {
  cd "$srcdir/$pkgname/target/release"
  local version
  version=$(./mcb-todo --version)
  [[ $version == "mcb-todo $pkgver" ]]
  ./mcb-todo compatibility >/dev/null
  ./mcb-todo desktop-ui >/dev/null
  ./mcb-todo workspace-ui --help >/dev/null
}

package() {
  cd "$srcdir/$pkgname"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
