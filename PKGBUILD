# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>

# Decodes one picture for Meridian, shut off from everything but its input
# and output. Needed at runtime by Meridian apps (e.g. movo) to decode
# picture data out of process (Raster, SVG, HEIC, AVIF).

pkgname=meridian-picture-loader
pkgver=0.12.0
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
sha256sums=('79bb0a7c4ab8e5ee853d4967b699b7771148ac9ff87eb9db02fa279d2341b34c')

build() {
  cd "$pkgname-$pkgver"
  cargo build --release --locked
}

package() {
  install -Dm755 "$pkgname-$pkgver/target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
}
