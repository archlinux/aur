# Maintainer: Lennard Hofmann <lennard dot hofmann at web dot de>
pkgname=python-graph-genus
_name=graph_genus
pkgver=0.1.4
pkgrel=1
pkgdesc='Python/SageMath interface for computing the genus of a graph'
arch=(x86_64)
url="https://github.com/SanderGi/Genus"
license=(GPL-2.0-or-later)
depends=(python)
makedepends=(python-build python-installer python-setuptools)
source=("https://files.pythonhosted.org/packages/source/${_name::1}/${_name//-/_}/${_name//-/_}-$pkgver.tar.gz")
sha256sums=('a9c474cf6fdc67ce70c392f7b3499b0c4813dc64c2d3d11afaffe0a3f30045ed')

build() {
	cd $_name-$pkgver
	python -m build --wheel --no-isolation
}

package() {
	cd $_name-$pkgver
	python -m installer --destdir="$pkgdir" dist/*.whl
}
