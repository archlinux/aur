pkgname=urxvt-tabbedex
pkgver=26.49
pkgrel=1

pkgdesc="Tabbed plugin for rxvt-unicode with many enhancements "
url='https://github.com/mina86/urxvt-tabbedex'
arch=("any")
license=("GPL-3.0-or-later")
depends=('rxvt-unicode')
makedepends=('perl')
install=urxvt-tabbedex.install
# https://github.com/mina86/$pkgname/archive/v$pkgver.tar.gz
source=(https://github.com/mina86/$pkgname/releases/download/v$pkgver/$pkgname-$pkgver.tar.bz2
        urxvt-tabbedex.install)

sha256sums=('528c6d4fed60c4d845a132d3aea4971b9aec1d647755ef57799bb3bd8f8030d8'
            '7f723f5e3509e96fab53f1653b647947ee0350dc92127c9c3e7c2579dbcd4658')

build() {
	# Make sure PATH is updated to include pod2man.
	which pod2man >/dev/null 2>&1 || source /etc/profile
	make -C "$srcdir/$pkgname-$pkgver"
}

package() {
	make -C "$srcdir/$pkgname-$pkgver" DESTDIR="$pkgdir" install
}
