# Maintainer: metaneutrons
#
# A template: .github/scripts/package-manifests.sh fills in the @...@ values of a
# release. Everything is installed from the release archive of the architecture.
pkgname=snapdog-client
pkgver=0.38.2
pkgrel=1
pkgdesc="SnapDog multiroom audio client with F32+LZ4 codec, parametric EQ, and encryption"
arch=('x86_64' 'aarch64')
url="https://github.com/SnapDogRocks/snapdog"
license=('GPL-3.0-only')
depends=('alsa-lib' 'avahi')
backup=('etc/default/snapdog-client')
source_x86_64=("https://github.com/SnapDogRocks/snapdog/releases/download/v0.38.2/snapdog-v0.38.2-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("https://github.com/SnapDogRocks/snapdog/releases/download/v0.38.2/snapdog-v0.38.2-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('30c4ee66c3f5b1d716b22116909661187dea8cb220076afbc1224312d59ce28d')
sha256sums_aarch64=('6075a41609108d9558ba3cabb04acbfdb6e7f4c3c3bce51a6855feeca7f51e09')

package() {
  cd "snapdog-v0.38.2-${CARCH}-unknown-linux-gnu"
  install -Dm755 snapdog-client "$pkgdir/usr/bin/snapdog-client"
  install -Dm644 packaging/snapdog-client.service "$pkgdir/usr/lib/systemd/system/snapdog-client.service"
  install -Dm644 packaging/snapdog-client.default "$pkgdir/etc/default/snapdog-client"
  install -Dm644 packaging/snapdog-client.conf "$pkgdir/usr/share/dbus-1/system.d/snapdog-client.conf"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
