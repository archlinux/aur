# Maintainer: MCB-SMART-BOY <177301053+MCB-SMART-BOY@users.noreply.github.com>
pkgname=mcb
pkgver=0.10.0
pkgrel=1
pkgdesc='Local package manager, plugin supervisor and reference client for mcb'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcb'
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'bubblewrap' 'util-linux')
makedepends=('cargo')
options=('!lto')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.gz")
sha256sums=('34c80afd9c084cf411ad6e04e65b85776fd38b6ea915c995442e729d252d8df2')

build() {
  cd "$srcdir/$pkgname"
  unset CARGO_BUILD_TARGET
  export CARGO_TARGET_DIR="$PWD/target"
  cargo xtask build --release
}

check() {
  cd "$srcdir/$pkgname/target/release"
  local version profile
  version=$(./mcb --version)
  [[ $version == "mcb $pkgver" ]]
  version=$(./mcb-client --version)
  [[ $version == "mcb-client $pkgver" ]]
  profile=$(./mcb compatibility)
  ./mcb compatibility check <<< "$profile" >/dev/null
}

package() {
  cd "$srcdir/$pkgname"
  install -Dm755 -t "$pkgdir/usr/bin" target/release/{mcb,mcb-client}
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
