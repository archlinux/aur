# Maintainer: Umar Alfarouk <medrivia@gmail.com>

pkgbase=openmono-nerd
pkgname=('ttf-openmono-nerd' 'woff2-openmono-nerd')
pkgver=1.002
pkgrel=1
arch=('any')
url="https://github.com/anomalyco/openmono"
license=('OFL-1.1')
source=("OpenMonoNerd-$pkgver.zip::https://github.com/anomalyco/openmono/releases/download/v$pkgver/OpenMonoNerd-$pkgver.zip")
sha256sums=('77ecbe3fa29248543b679f8a9dbb16707074343dfe06fb42bd233fb5d11549ea')

package_ttf-openmono-nerd() {
  pkgdesc="OpenMono monospace family with Nerd Fonts icons, for terminals"
  install -Dm644 -t "$pkgdir/usr/share/fonts/$pkgname" "$srcdir/OpenMonoNerd-$pkgver/ttf/"*.ttf
  install -Dm644 "$srcdir/OpenMonoNerd-$pkgver/OFL.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_woff2-openmono-nerd() {
  pkgdesc="OpenMono monospace family with Nerd Fonts icons (WOFF2 format, for the web)"
  install -Dm644 -t "$pkgdir/usr/share/fonts/$pkgname" "$srcdir/OpenMonoNerd-$pkgver/woff2/"*.woff2
  install -Dm644 "$srcdir/OpenMonoNerd-$pkgver/OFL.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
