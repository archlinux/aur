# Maintainer: gimgiwer
pkgname=fwbridge
pkgver=0.1.0
pkgrel=1
pkgdesc='OEM Windows BIOS/UEFI package bridge for fwupd and UEFI Capsule-on-Disk'
arch=('x86_64')
url='https://github.com/gimgiwer/fwbridge'
license=('GPL-3.0-or-later')
depends=('glibc')
makedepends=('cargo')
conflicts=('fwbridge-bin' 'fwbridge-git')
source=("$pkgname-$pkgver.tar.gz::https://github.com/gimgiwer/fwbridge/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('00aadca66f4f7c06b9fb9a720d303aa5007b87b79ccddedbc10c00a9747b0711')

prepare() {
  cd "$srcdir/fwbridge-$pkgver"
  cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
  cd "$srcdir/fwbridge-$pkgver"
  cargo build --frozen --release -p fwbridge-cli
}

check() {
  cd "$srcdir/fwbridge-$pkgver"
  cargo test --frozen --workspace --all-features
}

package() {
  cd "$srcdir/fwbridge-$pkgver"
  install -Dm0755 target/release/fwbridge "$pkgdir/usr/bin/fwbridge"
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
