# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-bin
pkgver=0.27.0
pkgrel=1
pkgdesc="Roleplay from the command line."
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
sha256sums_x86_64=('5065d791d4aca3666d7ac14db868f0b0918310d77ea23dc4e7b19aa96aa222b5')
sha256sums_aarch64=('813e56ca5cdc365a102d89e8228d71d8ac0d728bfa37a31924efb52512d61cf5')
sha256sums_armv7h=('3879dfeb0fb90bf3310204843edd86ba0725918f0cbe29241945b6a1a2b46dea')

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
