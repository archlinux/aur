# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>

pkgname=python-enaml
_pkg=enaml
pkgver=0.20.0
pkgrel=1
pkgdesc='Declarative DSL for building rich user interfaces in Python'
arch=('x86_64')
url=https://github.com/nucleic/enaml
license=('BSD-3-Clause')
depends=('python>=3.11.2' 'python-atom>=0.14.0' 'python-bytecode>=0.19.0'
         'python-kiwisolver>=1.5.1' 'python-pegen>=0.3.0')
makedepends=(
	'python-build'
	'python-cppy'
	'python-installer'
	'python-setuptools'
	'python-setuptools-scm'
	'python-sphinx'
	'python-wheel')
optdepends=('python-pyqt5' 'pyside2' 'python-pyqt6' 'pyside6')
checkdepends=('python-pyqt6' 'python-qtpy'
              'python-pytest'
              'python-pytest-qt')
source=("$pkgname-$pkgver.tar.gz::https://files.pythonhosted.org/packages/source/e/$_pkg/$_pkg-$pkgver.tar.gz")
sha256sums=('3c6efc1e90c8f8a409c27507e897c1d4a888b823feb61dfb4c167bad83f62f0d')

prepare() {
	cd "$_pkg-$pkgver"
	sed -i "/sphinx.ext.graphviz/d; /^html_theme = /d" docs/source/conf.py
        rm tests/core/test_looper.py
        rm tests/core/test_storage.py
        rm tests/core/test_zipimporter.py
        rm tests/test_*.py
        rm -r tests/qt
        rm -r tests/widgets
}

build() {
	cd "$_pkg-$pkgver"
	python -m build --wheel --no-isolation
	local python_version="$(python -c 'import sys; print("".join(map(str, sys.version_info[:2])))')"
	PYTHONPATH="$PWD/build/lib.linux-$CARCH-cpython-$python_version" make -C docs man
}

check() {
	cd "$_pkg-$pkgver"
	local python_version="$(python -c 'import sys; print("".join(map(str, sys.version_info[:2])))')"
	QT_QPA_PLATFORM=offscreen QT_API=pyqt6 PYTHONPATH="$PWD/build/lib.linux-$CARCH-cpython-$python_version" python -P -m pytest -x
}

package() {
	cd "$_pkg-$pkgver"
	PYTHONHASHSEED=0 python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 docs/build/man/enaml.1 -t "$pkgdir/usr/share/man/man1/"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
