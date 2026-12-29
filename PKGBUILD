# Maintainer: gimgiwer
pkgname=fwbridge-git
pkgver=r32.ga810287
pkgrel=1
pkgdesc='Extract BIOS and UEFI images from Windows installers and build fwupd CAB archives (development version)'
arch=('x86_64')
url='https://github.com/gimgiwer/fwbridge'
license=('GPL-3.0-or-later')
depends=('glibc')
# GCC LTO objects from ring cannot be linked by rust-lld.
options=('!lto')
makedepends=('cargo' 'git')
provides=('fwbridge')
conflicts=('fwbridge' 'fwbridge-bin')
source=('git+https://github.com/gimgiwer/fwbridge.git')
b2sums=('SKIP')

pkgver() {
  cd "$srcdir/fwbridge"
  printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/fwbridge"
  cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
  cd "$srcdir/fwbridge"
  cargo build --frozen --release -p fwbridge-cli
}

check() {
  cd "$srcdir/fwbridge"
  cargo test --frozen --workspace --all-features
}

package() {
  cd "$srcdir/fwbridge"
  install -Dm0755 target/release/fwbridge "$pkgdir/usr/bin/fwbridge"
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm0644 README-ru.md "$pkgdir/usr/share/doc/$pkgname/README-ru.md"
  install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
