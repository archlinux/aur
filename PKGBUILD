# Maintainer: Atharva Potdar <atharva-potdar@users.noreply.github.com>
pkgname=fraypad-bin
pkgver=0.6.2
pkgrel=1
pkgdesc="High-performance virtual control software for Linux"
arch=('x86_64')
url="https://github.com/fraypad-hq/fraypad"
license=('Apache-2.0')
provides=('fraypad')
conflicts=('fraypad')
source=("fraypad-${pkgver}.tar.gz::https://github.com/fraypad-hq/fraypad/releases/download/v0.6.2/fraypad-linux-x86_64.tar.gz")
sha256sums=('b7530f486066e5a68bd928ef63df2c0c4248b0ad7083e7364fd3779651f31424')

package() {
    install -Dm755 "$srcdir/fraypad-linux-x86_64" "$pkgdir/usr/bin/fraypad"
}
