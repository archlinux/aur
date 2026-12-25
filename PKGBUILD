# Maintainer: Fermín Olaiz <fermin@olaiz.net>
# Contributor: Daniel Peukert <daniel@peukert.cc>
# Contributor: Michał Wojdyła < micwoj9292 at gmail dot com >
# Contributor: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Dario Pellegrini <pellegrini.dario at gmail dd0f5c4e.diffot com>
_projectname='imapclient'
pkgname="python-$_projectname"
pkgver=4.3.0
pkgrel=1
pkgdesc='Easy-to-use, Pythonic and complete IMAP client library'
arch=('any')
url="https://github.com/mjs/$_projectname"
license=('BSD-3-Clause')
depends=('python>=3.8.0')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/$pkgver.tar.gz")
b2sums=('d038a56e37680c1df949ba4ce6212e6155f678e690047a73874cd3cf69850f00019b52e86d88085f5d26f1fc2e36cc0dfb405c6b97553918cf908d122cb99638')

_sourcedirectory="$_projectname-$pkgver"

build() {
	cd "$srcdir/$_sourcedirectory/"
	python -m build --wheel --no-isolation
}

check() {
	cd "$srcdir/$_sourcedirectory/"
	# This test patches sys.version_info to (3, 8, 0), which also fools
	# pytest's own unittest subTest handling into its Python <3.11 code path
	pytest --deselect 'tests/test_imapclient.py::TestCreateIMAP4::test_python_38_rejects_connect_timeout'
}

package() {
	cd "$srcdir/$_sourcedirectory/"
	python -m installer --destdir="$pkgdir" 'dist/'*'.whl'

	install -dm755 "$pkgdir/usr/share/licenses/$pkgname/"
	install -Dm644 'COPYING' "$pkgdir/usr/share/licenses/$pkgname/BSD-3-Clause"
}
