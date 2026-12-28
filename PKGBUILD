# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-bin-tract-onnx
pkgver=0.25.3
pkgrel=1
pkgdesc="Roleplay from the command line. (Tract + ONNX Runtime LocalOnnx runtimes)"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/qxb3/tarpi"
license=('MIT')
depends=('glibc' 'gcc-libs')
conflicts=('tarpi' 'tarpi-tract' 'tarpi-onnx' 'tarpi-tract-onnx' 'tarpi-bin' 'tarpi-bin-tract' 'tarpi-bin-onnx')
provides=('tarpi')
options=(!strip)
source=("LICENSE::$url/raw/v$pkgver/LICENSE")
source_x86_64=(
  "tarpi-$pkgver-x86_64-tract-onnx::$url/releases/download/v$pkgver/tarpi-x86_64-unknown-linux-gnu-tract-onnx"
  "libwebgpu_dawn.so::$url/releases/download/v$pkgver/libwebgpu_dawn.so"
)
source_aarch64=("tarpi-$pkgver-aarch64-tract-onnx::$url/releases/download/v$pkgver/tarpi-aarch64-unknown-linux-gnu-tract-onnx")
source_armv7h=("tarpi-$pkgver-armv7h-tract-onnx::$url/releases/download/v$pkgver/tarpi-armv7-unknown-linux-gnueabihf-tract-onnx")
sha256sums=('258e9e642861c1b29cda3340766a90177481ace23f47bf0b4e2960c90bc5d247')
sha256sums_x86_64=('97e0819276a2d9a084c5ec1ba3950daaf1875ea9d2122fb33e9b7f867c1fb2af' 'c8f5d561f502b40a119fba5091d45174dcb8940c4685cd1607c6ee035de4fc42')
sha256sums_aarch64=('1a1db909e746d40b52be8d5ee02b7a8dd5dd6790b5de2ff1f8a7bfb2bba5341f')
sha256sums_armv7h=('64c3d97edda5566caef948bc72584866df2dcf294dbd4a1c9b21c3958835074b')

package() {
  case "$CARCH" in
    x86_64) _bin="tarpi-$pkgver-x86_64-tract-onnx" ;;
    aarch64) _bin="tarpi-$pkgver-aarch64-tract-onnx" ;;
    armv7h) _bin="tarpi-$pkgver-armv7h-tract-onnx" ;;
    *) echo "no pre-built binary for $CARCH" >&2; return 1 ;;
  esac
  install -Dm755 "$_bin" "$pkgdir/usr/bin/tarpi"
  if [ "$CARCH" = x86_64 ] && [ -f libwebgpu_dawn.so ]; then
    install -Dm755 libwebgpu_dawn.so "$pkgdir/usr/lib/libwebgpu_dawn.so"
  fi
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
