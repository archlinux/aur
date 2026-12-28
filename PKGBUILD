# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-bin-onnx
pkgver=0.25.4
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
sha256sums_x86_64=('f844ad67222429b1cdda617d8715e527d204eb7843f85b6263f52941ee97e68d' 'c8f5d561f502b40a119fba5091d45174dcb8940c4685cd1607c6ee035de4fc42')
sha256sums_aarch64=('3103f1b0db6525b1a615177dcb3e274546a492e3165e96e1c07cb5a5d8ade3d9')
sha256sums_armv7h=('4e0347f13f5d9e0a68599f5f8b92b5a861461e0157634165d519ba412168953d')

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
