# Maintainer: Thomas Kuschel <oe1tkt@gmail.com>
pkgname=cuptime
pkgver=1.4.2
pkgrel=1
pkgdesc="Fast, lightweight C replacement for tuptime, a historical system uptime tracker"
arch=('x86_64' 'aarch64')
url="https://github.com/tkuschel/cuptime"
license=('MIT')
depends=('sqlite')
install=cuptime.install
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('f339ab29dcbea558e64aa2389a37b96ee18a3264c1707aa8e657fbd5ef9e72f4')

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
