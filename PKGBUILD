# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-bin
pkgver=0.25.1
pkgrel=1
pkgdesc="Roleplay from the command line."
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/qxb3/tarpi"
license=('MIT')
depends=('glibc' 'gcc-libs')
conflicts=('tarpi' 'tarpi-tract' 'tarpi-onnx' 'tarpi-tract-onnx' 'tarpi-bin-tract' 'tarpi-bin-onnx' 'tarpi-bin-tract-onnx')
provides=('tarpi')
options=(!strip)
source=("LICENSE::$url/raw/v$pkgver/LICENSE")
source_x86_64=("tarpi-$pkgver-x86_64::$url/releases/download/v$pkgver/tarpi-x86_64-unknown-linux-gnu")
source_aarch64=("tarpi-$pkgver-aarch64::$url/releases/download/v$pkgver/tarpi-aarch64-unknown-linux-gnu")
source_armv7h=("tarpi-$pkgver-armv7h::$url/releases/download/v$pkgver/tarpi-armv7-unknown-linux-gnueabihf")
sha256sums=('258e9e642861c1b29cda3340766a90177481ace23f47bf0b4e2960c90bc5d247')
sha256sums_x86_64=('32bb85615d64fb57d79e66dfa27ec8d3f7bbebd1be04a611ea293648b13909b2')
sha256sums_aarch64=('cb712a3cf8286b4b7055c01f053d58bf92a1111a9a0c35a1871bc04cc1e58e23')
sha256sums_armv7h=('f8435773da5dba16b22644c2f032589399e27d6b8b5281392f6df3e3c93ad2ec')

package() {
  case "$CARCH" in
    x86_64) _bin="tarpi-$pkgver-x86_64" ;;
    aarch64) _bin="tarpi-$pkgver-aarch64" ;;
    armv7h) _bin="tarpi-$pkgver-armv7h" ;;
    *) echo "no pre-built binary for $CARCH" >&2; return 1 ;;
  esac
  install -Dm755 "$_bin" "$pkgdir/usr/bin/tarpi"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
