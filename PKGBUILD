# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=pixelflasher-bin
pkgver=12.6.0.0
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
sha256sums_x86_64=('3e0d28d2f095513da491022637e3baac830fe36a96262f4718f8b1bd807abd07')
sha256sums_aarch64=('577f80650e0d4574967e763fbd3c9cf0aa759890069ec830070638fe43780497')

package() {
  install -Dm755 "PixelFlasher_${CARCH}-$pkgver" "$pkgdir/usr/bin/PixelFlasher"
  install -Dm644 icon-dark-256.png "$pkgdir/usr/share/pixmaps/pixelflasher.png"
  install -Dm644 PixelFlasher.desktop -t "$pkgdir/usr/share/applications/"
}
