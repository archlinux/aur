# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=sox_ng2-bin
pkgver=15.1.1
pkgrel=1
pkgdesc="Yet another Swiss Army Knife of sound processing utilities"
arch=('aarch64' 'x86_64')
url="https://codeberg.org/sox_ng/sox_ng2"
license=('GPL-2.0-or-later' 'LGPL-2.1-or-later')
depends=('glibc' libasound.so)
provides=("sox_ng2=$pkgver")
conflicts=('sox_ng2')
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::https://codeberg.org/sox_ng/sox_ng2/releases/download/sox_ng2-$pkgver/sox_ng2-$pkgver-linux-arm64.tar.gz")
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::https://codeberg.org/sox_ng/sox_ng2/releases/download/sox_ng2-$pkgver/sox_ng2-$pkgver-linux-x64.tar.gz")
sha256sums_aarch64=('fd61f8c84aa6307f416a6bddf8493c914938e20392524271b561fb3c4dc47682')
sha256sums_x86_64=('2c138a3dae171d8d982f73d9b8f4b93a9f6e7503ca7031b5fb44a903b04a22fc')


package() {
  if [ "$CARCH" = "aarch64" ]; then
    cd "sox_ng2-$pkgver-linux-arm64"
  elif [ "$CARCH" = "x86_64" ]; then
    cd "sox_ng2-$pkgver-linux-x64"
  fi

  install -d "$pkgdir/usr/bin"
  cp -R bin/* "$pkgdir/usr/bin"

  install -Dm644 doc/*.pdf -t "$pkgdir/usr/share/doc/sox_ng2"
  install -Dm644 doc/*.1 -t "$pkgdir/usr/share/man/man1"
  install -Dm644 doc/*.7 -t "$pkgdir/usr/share/man/man7"
}
