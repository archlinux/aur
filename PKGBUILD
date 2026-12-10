# Maintainer: Takahashi Rinta <1586182829@qq.com>

pkgname=ncrust-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Third-party NetEase Cloud Music client built with Kanesumi TreeApp'
arch=('x86_64')
url='https://github.com/GuitaristRin/Ncrust'
license=('MIT')
depends=('alsa-lib' 'gtk3' 'libsoup3' 'libxkbcommon' 'mesa' 'wayland' 'webkit2gtk-4.1')
provides=('ncrust')
conflicts=('ncrust')
options=('!debug')
source=(
  "$pkgname-$pkgver.tar.gz::$url/releases/download/CrateStack-20261210A/ncrust-linux-$CARCH-$pkgver.tar.gz"
  "LICENSE::$url/raw/CrateStack-20261210A/LICENSE"
  'ncrust.desktop'
)
sha256sums=(
  '8933b456ad9294f643fcd28e3f4bcae290577ac37961f0d8ad39c802ed3084e6'
  '1a2f5904fa2758bccc54dd2fb78009bb9a72b47a1720433ffc115eeb866ce64f'
  '2bb2df98900c0a6c0bfbc2dda4431daae812802c82e8d3705ee75803ab22fd57'
)

package() {
  install -Dm755 "$srcdir/ncrust-linux-$pkgver/ncrust" "$pkgdir/usr/bin/ncrust"
  install -Dm644 "$srcdir/ncrust-linux-$pkgver/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/ncrust-linux-$pkgver/AGENTS.md" "$pkgdir/usr/share/doc/$pkgname/AGENTS.md"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/ncrust.desktop" "$pkgdir/usr/share/applications/ncrust.desktop"
}
