# Maintainer: gimgiwer
pkgname=fwbridge
pkgver=0.3.1
pkgrel=1
pkgdesc='Extract BIOS and UEFI images from Windows installers and build fwupd CAB archives on Linux'
arch=('x86_64')
url='https://github.com/gimgiwer/fwbridge'
license=('GPL-3.0-or-later')
depends=('glibc')
# GCC LTO objects from ring cannot be linked by rust-lld.
options=('!lto')
makedepends=('cargo')
conflicts=('fwbridge-bin' 'fwbridge-git')
_commit=9c7670450c6f92337f02d0425316b57a6df0f21f
source=("$pkgname-$pkgver.tar.gz::https://github.com/gimgiwer/fwbridge/archive/$_commit.tar.gz")
sha256sums=('95de4e90c3c04127eca19c5363e9fc444fc9d39057e705f850860362377c66a3')

prepare() {
  cd "$srcdir/fwbridge-$_commit"
  cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
  cd "$srcdir/fwbridge-$_commit"
  cargo build --frozen --release -p fwbridge-cli
}

check() {
  cd "$srcdir/fwbridge-$_commit"
  cargo test --frozen --workspace --all-features
}

package() {
  cd "$srcdir/fwbridge-$_commit"
  install -Dm0755 target/release/fwbridge "$pkgdir/usr/bin/fwbridge"
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm0644 README-ru.md "$pkgdir/usr/share/doc/$pkgname/README-ru.md"
  install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
