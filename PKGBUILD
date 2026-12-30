pkgname=skwd-drawing-model-light
pkgver=1.0.1
pkgrel=1
pkgdesc='Lighter drawing models for Skwd Deck that run on the processor'
arch=(x86_64)
url='https://github.com/liixini/skwd-drawing-model-light'
license=(Apache-2.0 MIT)
depends=(gcc-libs glibc 'skwd-deck>=1.0.0_beta.27' 'skwd-lens-model>=1.0.0' 'skwd-lens-model<1.1.0' vulkan-icd-loader)
makedepends=(jq)
options=(!strip !debug)
source=("$pkgname-$pkgver.tar.xz::https://github.com/liixini/skwd-wall/releases/download/v1.0.1/skwd-drawing-model-light-1.0.1.tar.xz")
sha256sums=('a01b70806623d1295a72ea8e3a9a04e80a2030703a929caa15d8370c4c265944')

package() {
  install -d "$pkgdir/usr/share/skwd-deck/models"
  cp -a "$srcdir/$pkgname-$pkgver/drawing" "$pkgdir/usr/share/skwd-deck/models/drawing-light"
  jq '.device = "cpu"' "$srcdir/$pkgname-$pkgver/drawing/pack.json" > "$pkgdir/usr/share/skwd-deck/models/drawing-light/pack.json"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  install -m644 "$srcdir/$pkgname-$pkgver/licenses/"* \
    "$pkgdir/usr/share/licenses/$pkgname/"
}
