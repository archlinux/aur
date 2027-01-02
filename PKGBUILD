# Maintainer: MCB-SMART-BOY <177301053+MCB-SMART-BOY@users.noreply.github.com>
pkgname=mcb-todo
pkgver=0.8.0
pkgrel=1
pkgdesc='Local task storage and planning for mcb'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcb-todo'
license=('Apache-2.0')
depends=('mcb=0.9.0' 'glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.gz")
sha256sums=('1f8b9dcc4dda47ec0d5db15a9b95aa30b9c6f6537feaf539271509e8bf94decd')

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
