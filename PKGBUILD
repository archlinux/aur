# Maintainer: Fermín Olaiz <fermin@olaiz.net>
# Contributor: Daniel Peukert <daniel@peukert.cc>
# Contributor: Michał Wojdyła < micwoj9292 at gmail dot com >
# Contributor: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Dario Pellegrini <pellegrini.dario at gmail dd0f5c4e.diffot com>

_projectname='imapclient'
pkgname="python-$_projectname"
pkgver=5.0.0
pkgrel=1
pkgdesc='Easy-to-use, Pythonic and complete IMAP client library'
arch=('any')
url="https://github.com/mjs/$_projectname"
license=('BSD-3-Clause')
depends=('python>=3.8.0')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/$pkgver.tar.gz")
b2sums=('3500fa6f91491ad6d81791da3b26eb19410fa27b67b417fdc9d8acc5c3c2afa102d9ae90da352d9b4af449c12dbf499332fb06c15f935f8ca6fe52a283d8c545')

_sourcedirectory="$_projectname-$pkgver"

build() {
	cd "$srcdir/$_sourcedirectory/"
	python -m build --wheel --no-isolation
}

check() {
	cd "$srcdir/$_sourcedirectory/"
	pytest
}

package() {
	cd "$srcdir/$_sourcedirectory/"
	python -m installer --destdir="$pkgdir" 'dist/'*'.whl'

	install -dm755 "$pkgdir/usr/share/licenses/$pkgname/"
	install -Dm644 'COPYING' "$pkgdir/usr/share/licenses/$pkgname/BSD-3-Clause"
}
