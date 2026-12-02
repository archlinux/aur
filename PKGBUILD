# Maintainer: Umar Alfarouk <medrivia@gmail.com>

pkgbase=openmono-nerd
pkgname=('ttf-openmono-nerd' 'woff2-openmono-nerd')
pkgver=1.001
pkgrel=1
arch=('any')
url="https://github.com/anomalyco/openmono"
license=('OFL-1.1')
source=("OpenMonoNerd-$pkgver.zip::https://github.com/anomalyco/openmono/releases/download/v$pkgver/OpenMonoNerd-$pkgver.zip")
sha256sums=('1ce41fc09ec180244ecc1c15d01da2b755fe49128c47964b8a23e7631dc0e667')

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
