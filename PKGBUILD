# Maintainer: wallace
pkgname=gcode-thumbnailer
pkgver=0.1.0
pkgrel=1
pkgdesc="Thumbnails for FDM gcode files: the slicer's embedded thumbnail, or a render of the toolpaths"
arch=('any')
url="https://github.com/wallace11/gcode-thumbnailer"
license=('MIT')
depends=('python' 'python-numpy' 'python-pillow')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=("https://files.pythonhosted.org/packages/source/g/$pkgname/${pkgname//-/_}-$pkgver.tar.gz")
sha256sums=('7edd3547930d7dad2922db0512ce63b1aa8910c4b0f30ec6a9fba55dd4a05d51')

build() {
  cd "${pkgname//-/_}-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "${pkgname//-/_}-$pkgver"
  PYTHONPATH="$PWD/src" python -m pytest -q
}

package() {
  cd "${pkgname//-/_}-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
