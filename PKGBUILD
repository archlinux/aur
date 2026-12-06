# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=sox_ng2-bin
pkgver=15.0.0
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
sha256sums_aarch64=('e395c6fcacf0581ab118fc11a6adddf651bbd823a4392a5e17019cd1deeba30b')
sha256sums_x86_64=('a0eddfed2972f1f95df60eb69f75605d5211af411c91113f9d550bae467b096c')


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
