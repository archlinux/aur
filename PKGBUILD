# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>

# Decodes one picture for Meridian, shut off from everything but its input
# and output. Needed at runtime by Meridian apps (e.g. movo) to decode
# picture data out of process (Raster, SVG, HEIC, AVIF).

pkgname=meridian-picture-loader
pkgver=0.10.1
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
sha256sums=('82a3b13877b8552942a2710c1b2c49bcf9149c5592c75dbcd0998e26817b01c8')

build() {
  cd "$pkgname-$pkgver"
  cargo build --release --locked
}

package() {
  install -Dm755 "$pkgname-$pkgver/target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
}
