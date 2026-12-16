# Maintainer: Frestein <fresteinart@gmail.com>

pkgname=tclint-git
pkgver=0.8.0.r6.g04b377d
pkgrel=6
pkgdesc="Tcl linter, formatter and language server"
arch=('any')
url="https://github.com/nmoroze/tclint"
license=('MIT')
depends=('python>=3.10' 'python-ply' 'python-pathspec' 'python-importlib-metadata' 'python-pygls' 'python-lsprotocol' 'python-voluptuous')
makedepends=('python-setuptools' 'python-wheel' 'python-build' 'python-installer' 'python-setuptools-scm' 'git')
provides=('tclint')
conflicts=('tclint')
source=("${pkgname}::git+https://github.com/nmoroze/tclint.git"
	"pygls-2.patch")
sha256sums=('SKIP'
	'0c68016acb53290bbd03df72945de3c7cf57c335e24dc141c6c21c0e599d6765')

prepare() {
	cd "${pkgname}"
	patch -p1 -i "$srcdir/pygls-2.patch"
}

pkgver() {
	cd "${pkgname}"
	git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
	cd "${pkgname}"
	python -m build --wheel --no-isolation
}

package() {
	cd "${pkgname}"
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

# vim:set ts=2 sw=2 et:
