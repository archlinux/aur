# Maintainer: Thomas Kuschel <oe1tkt@gmail.com>
pkgname=cuptime
pkgver=1.7.1
pkgrel=1
pkgdesc="Fast, lightweight C replacement for tuptime, a historical system uptime tracker"
arch=('x86_64' 'aarch64')
url="https://github.com/tkuschel/cuptime"
license=('MIT')
options=('!debug')
depends=('sqlite')
install=cuptime.install
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('e2101ca16169ebda645b5ba0404be27034e0ec29d102cbb099efd89abecc23f3')

build() {
    cd "$srcdir/${pkgname}-${pkgver}"
    make BUILD_INFO="$pkgver"
}

package() {
    cd "$srcdir/${pkgname}-${pkgver}"
    make DESTDIR="$pkgdir" PREFIX=/usr install
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 arch/cuptime.sysusers "$pkgdir/usr/lib/sysusers.d/cuptime.conf"
    install -Dm644 arch/cuptime.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/cuptime.conf"
}
