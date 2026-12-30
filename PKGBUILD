# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>

# Decodes one picture for Meridian, shut off from everything but its input
# and output. Needed at runtime by Meridian apps (e.g. movo) to decode
# picture data out of process (Raster, SVG, HEIC, AVIF).

pkgname=meridian-picture-loader
pkgver=0.11.0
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
sha256sums=('318426f8491571f39ea9dc8536c69b78b32b3f70a995f35ffbe3b44818651b78')

build() {
  cd "$pkgname-$pkgver"
  cargo build --release --locked
}

package() {
  install -Dm755 "$pkgname-$pkgver/target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
}
