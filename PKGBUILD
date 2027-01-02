# Maintainer: MCB-SMART-BOY <177301053+MCB-SMART-BOY@users.noreply.github.com>
pkgname=mcb-migrate
pkgver=0.11.0
pkgrel=1
pkgdesc='Inspect sealed backups and rehearse isolated migrations into mcb Vault'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcb-mail'
license=('Apache-2.0')
depends=('mcb=0.10.0' 'glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("$url/releases/download/v$pkgver/mcb-mail-$pkgver-source.tar.gz")
sha256sums=('0c0359c42b03ab00d002dcbb5b0f76617fae48a261be0c30c55dc512656a0d85')

build() {
  cd "$srcdir/mcb-mail"
  unset CARGO_BUILD_TARGET
  export CARGO_TARGET_DIR="$PWD/target"
  cargo xtask build --release -p mcb-migrate
}

check() {
  cd "$srcdir/mcb-mail/target/release"
  local version
  version=$(./mcb-migrate --version)
  [[ $version == "mcb-migrate $pkgver" ]]
  ./mcb-migrate --help >/dev/null
}

package() {
  cd "$srcdir/mcb-mail"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  local component
  for component in mcb-mail-imap mcb-mail-transport; do
    install -Dm644 "crates/$component/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/$component/LICENSE"
  done
}
