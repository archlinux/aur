# Maintainer: lemonxah <lemonxah@gmail.com>
pkgname=zestins
pkgver=1.5.2
pkgrel=1
pkgdesc="LV2 plugins from ZestBay: utility, meter, EQ, gate, compressor, delay, reverb, tone generator, synth and MIDI tools"
arch=('x86_64')
url="https://github.com/lemonxah/zestbay"
license=('MIT')
groups=('lv2-plugins' 'pro-audio')
depends=('glibc' 'libx11')
makedepends=('lv2' 'pkgconf')
optdepends=('zestbay: PipeWire patchbay that hosts these plugins')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8d7ab9bc33846ec7858977990ebc007e5c95ae6613d4908f19c466d715ab2857')

build() {
  cd "zestbay-$pkgver/zestins"
  make
}

package() {
  cd "zestbay-$pkgver/zestins"
  make install DESTDIR="$pkgdir" LV2_DIR=/usr/lib/lv2
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 ../LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
