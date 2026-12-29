# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-bin-onnx
pkgver=0.25.6
pkgrel=1
pkgdesc="Roleplay from the command line. (ONNX Runtime LocalOnnx runtime)"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/qxb3/tarpi"
license=('MIT')
depends=('glibc' 'gcc-libs')
conflicts=('tarpi' 'tarpi-tract' 'tarpi-onnx' 'tarpi-tract-onnx' 'tarpi-bin' 'tarpi-bin-tract' 'tarpi-bin-tract-onnx')
provides=('tarpi')
options=(!strip)
source=("LICENSE::$url/raw/v$pkgver/LICENSE")
source_x86_64=(
  "tarpi-$pkgver-x86_64-onnx::$url/releases/download/v$pkgver/tarpi-x86_64-unknown-linux-gnu-onnx"
  "libwebgpu_dawn.so::$url/releases/download/v$pkgver/libwebgpu_dawn.so"
)
source_aarch64=("tarpi-$pkgver-aarch64-onnx::$url/releases/download/v$pkgver/tarpi-aarch64-unknown-linux-gnu-onnx")
source_armv7h=("tarpi-$pkgver-armv7h-onnx::$url/releases/download/v$pkgver/tarpi-armv7-unknown-linux-gnueabihf-onnx")
sha256sums=('258e9e642861c1b29cda3340766a90177481ace23f47bf0b4e2960c90bc5d247')
sha256sums_x86_64=('16593a7564ff4039b9922f9b767403f0f37b1cce6f46b689114d4b3a3d5f0d50' 'c8f5d561f502b40a119fba5091d45174dcb8940c4685cd1607c6ee035de4fc42')
sha256sums_aarch64=('e6809ffdc42ce599cc9c1b566dc3ddc908b8e562ccaf06770f81c76a61685a2e')
sha256sums_armv7h=('cc7281d80e43a9f1e3ed0b52e077cc23870765d3ea5283d52add74f90a2f8406')

package() {
  case "$CARCH" in
    x86_64) _bin="tarpi-$pkgver-x86_64-onnx" ;;
    aarch64) _bin="tarpi-$pkgver-aarch64-onnx" ;;
    armv7h) _bin="tarpi-$pkgver-armv7h-onnx" ;;
    *) echo "no pre-built binary for $CARCH" >&2; return 1 ;;
  esac
  install -Dm755 "$_bin" "$pkgdir/usr/bin/tarpi"
  if [ "$CARCH" = x86_64 ] && [ -f libwebgpu_dawn.so ]; then
    install -Dm755 libwebgpu_dawn.so "$pkgdir/usr/lib/libwebgpu_dawn.so"
  fi
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
