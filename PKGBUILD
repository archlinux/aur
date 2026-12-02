# Maintainer: Umar Alfarouk <medrivia@gmail.com>

pkgbase=openmono
pkgname=('ttf-openmono' 'woff2-openmono')
pkgver=1.001
pkgrel=1
arch=('any')
url="https://github.com/anomalyco/openmono"
license=('OFL-1.1')
source=("OpenMono-$pkgver.zip::https://github.com/anomalyco/openmono/releases/download/v$pkgver/OpenMono-$pkgver.zip")
sha256sums=('9432b508cb1e7a839262616e6967c58cdafcf18d1ef6dba46d11ac3695637477')

package_ttf-openmono() {
  pkgdesc="Monospace family for code and terminals by Anomaly (90 styles, code ligatures)"
  install -Dm644 -t "$pkgdir/usr/share/fonts/$pkgname" "$srcdir/OpenMono-$pkgver/ttf/"*.ttf
  install -Dm644 "$srcdir/OpenMono-$pkgver/OFL.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_woff2-openmono() {
  pkgdesc="Monospace family for code and terminals by Anomaly (WOFF2 format, for the web)"
  install -Dm644 -t "$pkgdir/usr/share/fonts/$pkgname" "$srcdir/OpenMono-$pkgver/woff2/"*.woff2
  install -Dm644 "$srcdir/OpenMono-$pkgver/OFL.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
