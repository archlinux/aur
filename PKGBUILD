# Maintainer: MCB-SMART-BOY <177301053+MCB-SMART-BOY@users.noreply.github.com>
pkgname=mcb-mail
pkgver=0.11.0
pkgrel=1
pkgdesc='IMAP and SMTP mail client with offline mail import for mcb'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcb-mail'
license=('Apache-2.0')
depends=('mcb=0.10.0' 'glibc' 'libgcc')
makedepends=('cargo')
optdepends=('libsecret: store account credentials via secret-tool and a Secret Service provider')
options=('!lto')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.gz")
sha256sums=('0c0359c42b03ab00d002dcbb5b0f76617fae48a261be0c30c55dc512656a0d85')

build() {
  cd "$srcdir/$pkgname"
  unset CARGO_BUILD_TARGET
  export CARGO_TARGET_DIR="$PWD/target"
  cargo xtask build --release -p mcb-mail-host
}

check() {
  cd "$srcdir/$pkgname/target/release"
  local version
  version=$(./mcb-mail --version)
  [[ $version == "mcb-mail $pkgver" ]]
  ./mcb-mail compatibility >/dev/null
  ./mcb-mail desktop-ui >/dev/null
  ./mcb-mail workspace-ui --help >/dev/null
  ./mcb-mail account private-input --help >/dev/null
}

package() {
  cd "$srcdir/$pkgname"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  local component
  for component in mcb-mail-imap mcb-mail-transport; do
    install -Dm644 "crates/$component/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/$component/LICENSE"
  done
}
