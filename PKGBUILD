pkgname=skwd-drawing-model
pkgver=2.0.2
pkgrel=1
pkgdesc='Most accurate drawing models for Skwd Deck, made for a graphics card'
arch=(x86_64)
url='https://github.com/liixini/skwd-drawing-model'
license=(Apache-2.0 MIT)
depends=(gcc-libs glibc 'skwd-deck>=1.0.1' 'skwd-lens-model>=1.0.0' 'skwd-lens-model<1.1.0' vulkan-icd-loader)
makedepends=(jq)
options=(!strip !debug)
source=("$pkgname-$pkgver.tar.xz::https://github.com/liixini/skwd-wall/releases/download/v1.0.1/skwd-drawing-model-2.0.2.tar.xz")
sha256sums=('f21f844eff650282bd3885a394b46e4cb257aeffbe7146cd5ddbb032b9190775')

package() {
  install -d "$pkgdir/usr/share/skwd-deck/models"
  cp -a "$srcdir/$pkgname-$pkgver/drawing" "$pkgdir/usr/share/skwd-deck/models/drawing"
  jq '.' "$srcdir/$pkgname-$pkgver/drawing/pack.json" > "$pkgdir/usr/share/skwd-deck/models/drawing/pack.json"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  install -m644 "$srcdir/$pkgname-$pkgver/licenses/"* \
    "$pkgdir/usr/share/licenses/$pkgname/"
}
