# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-bin-tract
pkgver=0.25.8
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
sha256sums_x86_64=('952c30f9c735e7141f8bef78034df0c8e1bdb14dcb06484016b54029e3906d04')
sha256sums_aarch64=('020a90147a3ae4192ef22a5977cb9bb400d46c76fb09c84033972474b3ea2a45')
sha256sums_armv7h=('57170cbac51c92c20e62330e27c68b6a239b2f4ca47c540b9a54977c4b220db5')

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
