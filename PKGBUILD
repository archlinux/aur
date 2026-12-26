# Maintainer: Project maintainers
pkgname=awob-listener-keyboard-backlight-bin
pkgver=0.1.11
pkgrel=1
pkgdesc='Keyboard backlight listener for awob'
url=https://github.com/jmylchreest/awob
arch=(x86_64)
license=(MIT)
depends=(awob-bin)
provides=(awob-listener-keyboard-backlight)
conflicts=(awob-listener-keyboard-backlight awob-git)

source=(awob-listener-keyboard-backlight-bin-0.1.11-x86_64-awob-0.1.11-x86_64-unknown-linux-gnu.tar.gz::https://github.com/jmylchreest/awob/releases/download/v0.1.11/awob-0.1.11-x86_64-unknown-linux-gnu.tar.gz)
sha256sums=(15df888919f87b5e86a34e860d707ad9a3e798a417a781bb10239a758e9e7abb)

package() {
  install -Dm755 "$srcdir/awob-0.1.11-x86_64-unknown-linux-gnu/bin/awob-listener-keyboard-backlight" "$pkgdir/usr/bin/awob-listener-keyboard-backlight"
  install -Dm644 "$srcdir/awob-0.1.11-x86_64-unknown-linux-gnu/LICENSE" "$pkgdir/usr/share/licenses/awob-listener-keyboard-backlight-bin/LICENSE"
}
