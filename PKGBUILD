# Maintainer: Thomas Kuschel <oe1tkt@gmail.com>
pkgname=cuptime
pkgver=1.3.4
pkgrel=1
pkgdesc="Fast, lightweight C replacement for tuptime, a historical system uptime tracker"
arch=('x86_64' 'aarch64')
url="https://github.com/tkuschel/cuptime"
license=('MIT')
depends=('sqlite')
install=cuptime.install
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('a6c46fedbc4f1f99f85201051bce1059b289f35680f68b5629e40f9ffc7c5434')

build() {
    cd "$srcdir/${pkgname}-${pkgver}"
    make
}

package() {
    cd "$srcdir/${pkgname}-${pkgver}"
    make DESTDIR="$pkgdir" PREFIX=/usr install
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 arch/cuptime.sysusers "$pkgdir/usr/lib/sysusers.d/cuptime.conf"
    install -Dm644 arch/cuptime.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/cuptime.conf"
}
