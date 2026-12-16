# Maintainer: Frestein <fresteinart@gmail.com>

pkgname=tclint
pkgver=0.9.0
pkgrel=5
pkgdesc="Tcl linter, formatter and language server"
arch=('any')
url="https://github.com/nmoroze/tclint"
license=('MIT')
depends=('python>=3.10' 'python-ply' 'python-pathspec' 'python-importlib-metadata' 'python-pygls' 'python-lsprotocol' 'python-voluptuous')
makedepends=('python-setuptools' 'python-wheel' 'python-build' 'python-installer' 'python-setuptools-scm' 'git')
source=("${pkgname}-${pkgver}::git+https://github.com/nmoroze/tclint.git#tag=v${pkgver}"
        "pygls-2.patch")
sha256sums=('f888d1cbbc1f6e093583edc9e8ad8b3c75dc6e00b6ed873583bba7a021ed797d'
            '0c68016acb53290bbd03df72945de3c7cf57c335e24dc141c6c21c0e599d6765')

prepare() {
	cd "${pkgname}-${pkgver}"
	patch -p1 -i "$srcdir/pygls-2.patch"
}

build() {
	cd "${pkgname}-${pkgver}"
	python -m build --wheel --no-isolation
}

package() {
	cd "${pkgname}-${pkgver}"
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

# vim:set ts=2 sw=2 et:
