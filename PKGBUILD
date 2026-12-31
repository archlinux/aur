# Maintainer: metaneutrons
#
# A template: .github/scripts/package-manifests.sh fills in the @...@ values of a
# release. Everything is installed from the release archive of the architecture.
pkgname=snapdog
pkgver=0.38.2
pkgrel=1
pkgdesc="Multi-room audio system with AirPlay, Snapcast, MQTT, and KNX integration"
arch=('x86_64' 'aarch64')
url="https://github.com/SnapDogRocks/snapdog"
license=('GPL-3.0-only')
depends=('alsa-lib' 'avahi' 'openssl')
backup=('etc/snapdog/snapdog.toml' 'etc/default/snapdog')
source_x86_64=("https://github.com/SnapDogRocks/snapdog/releases/download/v0.38.2/snapdog-v0.38.2-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("https://github.com/SnapDogRocks/snapdog/releases/download/v0.38.2/snapdog-v0.38.2-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('30c4ee66c3f5b1d716b22116909661187dea8cb220076afbc1224312d59ce28d')
sha256sums_aarch64=('6075a41609108d9558ba3cabb04acbfdb6e7f4c3c3bce51a6855feeca7f51e09')

package() {
  cd "snapdog-v0.38.2-${CARCH}-unknown-linux-gnu"
  install -Dm755 snapdog "$pkgdir/usr/bin/snapdog"
  install -Dm644 packaging/snapdog.service "$pkgdir/usr/lib/systemd/system/snapdog.service"
  install -Dm644 packaging/snapdog.default "$pkgdir/etc/default/snapdog"
  install -Dm644 packaging/snapdog.toml "$pkgdir/etc/snapdog/snapdog.toml"
  install -Dm644 packaging/snapdog.conf "$pkgdir/usr/share/dbus-1/system.d/snapdog.conf"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
