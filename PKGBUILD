# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi-bin
pkgver=0.11.0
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
sha256sums_x86_64=('2e705e19d7df0c2ee4dd1eb78b9b8e87781141a60e94bbaf083795636d9ae252')
sha256sums_aarch64=('7b1625744c8133c549461c276e0d6581d8d5e2c6cedafe759e8da80c4c217448')
sha256sums_armv7h=('fd9edd93a5d18be84c41f681bd6c86721112ba6b01124246b7227d20283b8d9e')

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
