# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=pixelflasher-bin
pkgver=12.5.0.0
pkgrel=1
pkgdesc="Pixel™ phone flashing GUI utility with features."
arch=('x86_64' 'aarch64')
url="https://github.com/badabing2005/PixelFlasher"
license=('GPL-3.0-or-later')
depends=(
  'glibc'
  'xdg-utils'
  'zlib'
)
optdepends=(
  'android-tools: Use system platform tools'
  'libnotify: Display system toast notifications'
  'scrcpy: Launch Screen Copy'
)
provides=('pixelflasher')
conflicts=('pixelflasher')
options=('!strip')
source=("https://raw.githubusercontent.com/badabing2005/PixelFlasher/v$pkgver/images/icon-dark-256.png"
        'PixelFlasher.desktop')
source_x86_64=("PixelFlasher_x86_64-$pkgver::$url/releases/download/v$pkgver/PixelFlasher_Ubuntu_24_04")
source_aarch64=("PixelFlasher_aarch64-$pkgver::$url/releases/download/v$pkgver/PixelFlasher_Ubuntu_24_04_arm64")
sha256sums=('32d3cd1ee316e6edae31eabf8335d7ed29445e1ff9b842c77060f900037f867c'
            'cd96ad8759d7cb5b530aa7b542b422be5f08d92ad92f28fcdf8413d3015dc7cb')
sha256sums_x86_64=('eae615a8da9910ae67bd7817dc0d87617bd46a37c97eaf86d99d410fd62ae0b5')
sha256sums_aarch64=('cb856af4e49ed149072f9c74c5fc931140833c3f6bd793365ffc7d274a212f46')

package() {
  install -Dm755 "PixelFlasher_${CARCH}-$pkgver" "$pkgdir/usr/bin/PixelFlasher"
  install -Dm644 icon-dark-256.png "$pkgdir/usr/share/pixmaps/pixelflasher.png"
  install -Dm644 PixelFlasher.desktop -t "$pkgdir/usr/share/applications/"
}
