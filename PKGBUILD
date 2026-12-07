# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Kian Kasad <kian@kasad.com>

_name=kirc
pkgname="${_name}-git"
pkgver=1.2.2.r0.5f3b746
pkgrel=2
pkgdesc="KISS for IRC, an IRC client written in POSIX C99"
arch=('x86_64')
url="https://github.com/mcpcpc/${_name}"
license=('MIT')
provides=("${_name}")
conflicts=("${_name}")
depends=('glibc')
makedepends=('git')

source=("git+$url")
md5sums=('SKIP')

pkgver() {
	cd "$srcdir/${_name}"
	printf "%s" "$(git describe --tags --long | sed 's/\([^-]*-\)g/r\1/;s/-/./g')"
}

build() {
	cd "$srcdir/${_name}"
	make
}

package() {
	cd "$srcdir/${_name}"
	make DESTDIR="$pkgdir" PREFIX="/usr" install
	install -TDm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

