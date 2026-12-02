# Maintainer: Umar Alfarouk <medrivia@gmail.com>

pkgbase=openmono-kinky
pkgname=('ttf-openmono-kinky' 'woff2-openmono-kinky')
pkgver=1.001
pkgrel=1
arch=('any')
url="https://github.com/anomalyco/openmono"
license=('OFL-1.1')
source=("OpenMonoKinky-$pkgver.zip::https://github.com/anomalyco/openmono/releases/download/v$pkgver/OpenMonoKinky-$pkgver.zip")
sha256sums=('b054472f69770da0dc687c1cf8f7cffefff57025dc11235cfee365725578a796')

package_ttf-openmono-kinky() {
  pkgdesc="OpenMono monospace family with eleven alternate letter shapes as defaults"
  install -Dm644 -t "$pkgdir/usr/share/fonts/$pkgname" "$srcdir/OpenMonoKinky-$pkgver/ttf/"*.ttf
  install -Dm644 "$srcdir/OpenMonoKinky-$pkgver/OFL.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_woff2-openmono-kinky() {
  pkgdesc="OpenMono monospace family with eleven alternate letter shapes as defaults (WOFF2 format, for the web)"
  install -Dm644 -t "$pkgdir/usr/share/fonts/$pkgname" "$srcdir/OpenMonoKinky-$pkgver/woff2/"*.woff2
  install -Dm644 "$srcdir/OpenMonoKinky-$pkgver/OFL.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
