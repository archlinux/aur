# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-bin-tract-onnx
pkgver=0.25.7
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
sha256sums_x86_64=('8a529ca431cfd7ae8e4cdcd87b3abdcbbfdf25f53852358a496fdecef5125c97' 'c8f5d561f502b40a119fba5091d45174dcb8940c4685cd1607c6ee035de4fc42')
sha256sums_aarch64=('0a1e0eb60db7e281727722ba41ae36a073dd51e091a5d20db5c8de25299fd77a')
sha256sums_armv7h=('77e5d71988be3bf7f7f1cb588bb1e7ad06813180c8a060d94b6e6f448c79f7b4')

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
