# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-bin
pkgver=0.10.2
pkgrel=1
pkgdesc="Roleplay from the command line (character-card terminal chat client, pre-built binary)"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/qxb3/tarpi"
license=('MIT')
depends=('glibc' 'gcc-libs')
conflicts=('tarpi')
provides=('tarpi')
options=(!strip)
source=("LICENSE::$url/raw/v$pkgver/LICENSE")
source_x86_64=("tarpi-$pkgver-x86_64::$url/releases/download/v$pkgver/tarpi-x86_64-unknown-linux-gnu")
source_aarch64=("tarpi-$pkgver-aarch64::$url/releases/download/v$pkgver/tarpi-aarch64-unknown-linux-gnu")
source_armv7h=("tarpi-$pkgver-armv7h::$url/releases/download/v$pkgver/tarpi-armv7-unknown-linux-gnueabihf")
sha256sums=('258e9e642861c1b29cda3340766a90177481ace23f47bf0b4e2960c90bc5d247')
sha256sums_x86_64=('e87fb4e53f06cfc09b7e18cc1ff897a3799cf3f95cf63565352c0368a2ec5ab9')
sha256sums_aarch64=('a3c535d9aaa22e741967e35504bd3e12d5f01c8bfcb79d4d1e16be1b2a47230d')
sha256sums_armv7h=('5f15b8ca0ecd7895c7db9588d3eccf02a1c9fcd4ee2bafe0f252fceb574ec047')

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
