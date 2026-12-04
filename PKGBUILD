# Maintainer: Benson Muite <benson_muite at emailplus dot org>


pkgname=inkcut
_pkg=inkcut
epoch=
pkgver=2.1.8
pkgrel=2
pkgdesc='An application for controlling 2D plotters, cutters, engravers, and CNC machines.'
arch=(any)
url=https://github.com/inkcut/inkcut
license=(GPLv3)
depends=(
	 'inkscape'
	 'python'
	 'python-enaml'
	 'python-enamlx>=0.6.6'
	 'python-twisted'
	 'python-pyqtgraph'
	 'python-qtconsole'
	 'python-pyserial'
	 'python-jsonpickle'
	 'python-lxml'
	 'python-pycups'
	 'python-pyqt6'
	 'python-qt-reactor')
depends+=(
	  'python-numpy')
makedepends=(
	'python-build'
	'python-installer'
	'python-setuptools'
	'python-setuptools-scm'
	'python-wheel')
optdepends=()
checkdepends=(
	'python-pytest'
	'python-pytest-qt')
source=("https://github.com/inkcut/inkcut/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('11c9be49b4ef24e58c2051a59f480953facc2c64770c464a6313ca996968505d')

build() {
	cd "$_pkg-$pkgver"
	python setup.py bdist_wheel
}

check() {
	cd "$_pkg-$pkgver"
	QT_QPA_PLATFORM=offscreen QT_API=pyqt6 PYTEST_QT_API=pyqt6 python -m pytest tests
}

package() {
	cd "$_pkg-$pkgver"
	python -m installer --destdir="$pkgdir" dist/*.whl
	# Inkscape extension
	mkdir -p "$pkgdir/usr/share/inkscape/extensions"
	cp -a plugins/inkscape/ink* "$pkgdir/usr/share/inkscape/extensions/"
	# Application launcher and icon
	install -Dm644 packaging/inkcut.desktop "$pkgdir/usr/share/applications/inkcut.desktop"
	install -Dm644 packaging/inkcut.png "$pkgdir/usr/share/pixmaps/inkcut.png"
	install -m755 -d "$pkgdir/usr/share/licenses/$pkgname/"
	install -m644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/"
}

