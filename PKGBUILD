# Maintainer: Hmgle <dustgle@gmail.com>

pkgname=graftcp
pkgver=0.11.0
pkgrel=1
pkgdesc="A flexible tool for redirecting a program's TCP, UDP, and DNS traffic to SOCKS5 or HTTP proxies."
arch=('x86_64')
url="https://github.com/hmgle/graftcp"
license=('GPL-3.0-or-later')
depends=('glibc')
makedepends=('go' 'gcc' 'make' 'pkgconf')
source=("$pkgname-$pkgver.tar.gz::https://github.com/hmgle/${pkgname}/archive/v${pkgver}.tar.gz")
sha256sums=('27bfe70c5e02236ef9305cc3281ea71970e0a3ebb1c6c368772e4ca653751a0c')

build() {
        cd "$srcdir/$pkgname-$pkgver"
        export GOFLAGS="${GOFLAGS:+$GOFLAGS }-modcacherw"
        make VERSION="v${pkgver}"
}

package() {
        cd "$srcdir/$pkgname-$pkgver"
        make VERSION="v${pkgver}" DESTDIR="$pkgdir/" PREFIX=/usr install
        install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
        install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
        install -Dm644 README.zh-CN.md "$pkgdir/usr/share/doc/$pkgname/README.zh-CN.md"
        install -Dm644 CHANGELOG.md "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
        install -Dm644 example-graftcp.conf "$pkgdir/usr/share/doc/$pkgname/examples/graftcp.conf"
        install -Dm644 example-mgraftcp.conf "$pkgdir/usr/share/doc/$pkgname/examples/mgraftcp.conf"
        install -Dm644 example-blacklist-ip.txt "$pkgdir/usr/share/doc/$pkgname/examples/blacklist-ip.txt"
        install -Dm644 example-whitelist-ip.txt "$pkgdir/usr/share/doc/$pkgname/examples/whitelist-ip.txt"
}
