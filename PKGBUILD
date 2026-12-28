# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-bin-tract
pkgver=0.25.4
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
sha256sums_x86_64=('e5bf7a300554537a4b53f479b15cd5972a399f701a3dd7a0e1fc0b9b0603d308')
sha256sums_aarch64=('7e588d0487468703bff9b10e31dec11c51245cf1a08916b9463db13b2d48a064')
sha256sums_armv7h=('0fa2bb787c8e4fb1f6cf9adbb65e99f525aee72f50453d664e579cf13e4ad502')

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
