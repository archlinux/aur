# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-bin
pkgver=0.22.0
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
sha256sums_x86_64=('e7ee7c0643428f7bd4ac0f53ab8a73e2ab57218444bc0022feb483d1dd6a04ed')
sha256sums_aarch64=('41223cd5b3f0243aa71cbdcfc0858590803b71a63c1aaf4591f0c70dde23a6da')
sha256sums_armv7h=('d0c541a915ce867c219d32c433625af11e33d0a3797485f6d15f8ab9950bff5c')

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
