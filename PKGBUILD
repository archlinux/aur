# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-bin-tract
pkgver=0.25.6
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
sha256sums_x86_64=('dc4d8c30cccb03f0c287a05c18d1bb47bb51b7aeb11a07501872f528e4edca7a')
sha256sums_aarch64=('b159a0dae9f1d2c59ae2a30d0b291f8671d55b881e1290e7949a873d59af3e34')
sha256sums_armv7h=('e70090a4ad3446e5bbb87bc7d7151ce1ee43f3d3c78ae3babc6b7d1f3402c7eb')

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
