# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=sox_ng2-bin
pkgver=15.1.2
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
sha256sums_aarch64=('1bc80c3d08b817285bf6ec6574237ed142e8c8823adb8fa551060789dee527e7')
sha256sums_x86_64=('a59cd0c358b9d120db6b1b724a4ba08dabd65190cf003e3cd4b4f9a50590b3e8')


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
