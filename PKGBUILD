# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>

# Decodes one picture for Meridian, shut off from everything but its input
# and output. Needed at runtime by Meridian apps (e.g. movo) to decode
# picture data out of process (Raster, SVG, HEIC, AVIF).

pkgname=meridian-picture-loader
pkgver=0.13.0
pkgrel=1
pkgdesc='Decodes one picture for Meridian, shut off from everything but its input and output'
arch=('x86_64')
url='https://github.com/hexmoss-dev/meridian'
license=('MIT' 'Apache-2.0')
depends=('gcc-libs' 'glibc')
makedepends=('cargo' 'rust')
optdepends=(
  'libde265: H.265/HEVC (HEIC) decoding'
  'dav1d: AV1/AVIF decoding'
)
source=("$pkgname-$pkgver.crate::https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate")
sha256sums=('2146511897c9d1ee219140324860cc4c2e5ec9d4bf2ab4bd1fabd3117f2fb6cd')

build() {
  cd "$pkgname-$pkgver"
  cargo build --release --locked
}

package() {
  install -Dm755 "$pkgname-$pkgver/target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
}
