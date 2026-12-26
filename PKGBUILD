# Maintainer: Project maintainers
pkgname=awob-listener-battery-bin
pkgver=0.1.11
pkgrel=1
pkgdesc='Battery and AC power listener for awob'
url=https://github.com/jmylchreest/awob
arch=(x86_64)
license=(MIT)
depends=(awob-bin libudev.so)
provides=(awob-listener-battery)
conflicts=(awob-listener-battery awob-git)

source=(awob-listener-battery-bin-0.1.11-x86_64-awob-0.1.11-x86_64-unknown-linux-gnu.tar.gz::https://github.com/jmylchreest/awob/releases/download/v0.1.11/awob-0.1.11-x86_64-unknown-linux-gnu.tar.gz)
sha256sums=(15df888919f87b5e86a34e860d707ad9a3e798a417a781bb10239a758e9e7abb)

package() {
  install -Dm755 "$srcdir/awob-0.1.11-x86_64-unknown-linux-gnu/bin/awob-listener-battery" "$pkgdir/usr/bin/awob-listener-battery"
  install -Dm644 "$srcdir/awob-0.1.11-x86_64-unknown-linux-gnu/LICENSE" "$pkgdir/usr/share/licenses/awob-listener-battery-bin/LICENSE"
}
