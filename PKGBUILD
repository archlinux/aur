# Maintainer: TJ Smith <tj@jarvispro.io>

pkgname='anodizer'
pkgver='0.31.2'
pkgrel=1
pkgdesc='A Rust-native release automation tool'
arch=('aarch64' 'x86_64')
url='https://github.com/tj-smith47/anodizer'
license=('MIT' 'Apache-2.0')
depends=('glibc')
makedepends=('rust' 'cargo')
conflicts=('anodizer')
provides=('anodizer')
source=("${pkgname}_${pkgver}.tar.gz::https://github.com/tj-smith47/anodizer/releases/download/v${pkgver}/anodizer-${pkgver}-source.tar.gz")
sha256sums=('5f70ce791f3a61d6bdbeeb451c2e9a0de2d006d423186946570daaf4a11b369d')

build() {
  cd "$srcdir/anodizer-${pkgver}"
  cargo build --release --locked
}

package() {
  cd "$srcdir/anodizer-${pkgver}"
  install -Dm755 "target/release/anodizer" "$pkgdir/usr/bin/anodizer"
  for _l in LICENSE*; do [ -e "$_l" ] && install -Dm644 "$_l" "$pkgdir/usr/share/licenses/$pkgname/$_l"; done
}