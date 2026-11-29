# Maintainer: Atharva Potdar <atharva-potdar@users.noreply.github.com>
pkgname=fraypad-bin
pkgver=0.6.3
pkgrel=1
pkgdesc="High-performance virtual control software for Linux"
arch=('x86_64')
url="https://github.com/fraypad-hq/fraypad"
license=('Apache-2.0')
provides=('fraypad')
conflicts=('fraypad')
source=("fraypad-${pkgver}.tar.gz::https://github.com/fraypad-hq/fraypad/releases/download/v0.6.3/fraypad-linux-x86_64.tar.gz")
sha256sums=('417aa0f33cc12009013dfd0351c95b2ba845e44cc0ceba3b7726eb0fb9e88daa')

package() {
    install -Dm755 "$srcdir/fraypad-linux-x86_64" "$pkgdir/usr/bin/fraypad"
}
