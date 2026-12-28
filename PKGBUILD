# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-bin-tract
pkgver=0.25.1
pkgrel=1
pkgdesc="Roleplay from the command line. (Tract LocalOnnx runtime)"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/qxb3/tarpi"
license=('MIT')
depends=('glibc' 'gcc-libs')
conflicts=('tarpi' 'tarpi-tract' 'tarpi-onnx' 'tarpi-tract-onnx' 'tarpi-bin' 'tarpi-bin-onnx' 'tarpi-bin-tract-onnx')
provides=('tarpi')
options=(!strip)
source=("LICENSE::$url/raw/v$pkgver/LICENSE")
source_x86_64=("tarpi-$pkgver-x86_64-tract::$url/releases/download/v$pkgver/tarpi-x86_64-unknown-linux-gnu-tract")
source_aarch64=("tarpi-$pkgver-aarch64-tract::$url/releases/download/v$pkgver/tarpi-aarch64-unknown-linux-gnu-tract")
source_armv7h=("tarpi-$pkgver-armv7h-tract::$url/releases/download/v$pkgver/tarpi-armv7-unknown-linux-gnueabihf-tract")
sha256sums=('258e9e642861c1b29cda3340766a90177481ace23f47bf0b4e2960c90bc5d247')
sha256sums_x86_64=('218eb2a675fe05788b59a1e014e388be2a79aed8b9055fe1f80b4c01352b9255')
sha256sums_aarch64=('b8ae7f844030a007cfacd709a12d1b78b1b9d3c629c06abe82d7f525a14313f6')
sha256sums_armv7h=('08c13d376d93984309a2ab53799086863a0a39a1d149fbb760fb586e4c223417')

package() {
  case "$CARCH" in
    x86_64) _bin="tarpi-$pkgver-x86_64-tract" ;;
    aarch64) _bin="tarpi-$pkgver-aarch64-tract" ;;
    armv7h) _bin="tarpi-$pkgver-armv7h-tract" ;;
    *) echo "no pre-built binary for $CARCH" >&2; return 1 ;;
  esac
  install -Dm755 "$_bin" "$pkgdir/usr/bin/tarpi"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
