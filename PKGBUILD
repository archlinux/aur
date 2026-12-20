# Maintainer: Ivan Batrakov <blackfan321 at disroot dot org>
# Contributor: Philipp A. <flying-sheep@web.de>
_name=yte
pkgname=python-$_name
pkgver=1.9.5
pkgrel=1
pkgdesc='YAML template engine with Python expressions'
arch=(any)
url=https://github.com/yte-template-engine
license=(MIT)
depends=(python-argparse_dataclass python-dpath python-yaml)
makedepends=(python-uv-build python-build python-installer python-wheel)
source=($_name-$pkgver.tar.gz::$url/yte/archive/refs/tags/v$pkgver.tar.gz)
sha256sums=('5787dabc07f8758557b877e3e7db0bdba82e89f80aef3ab0c427db58b782ac3c')

build() {
	cd $_name-$pkgver
	python -m build --wheel --no-isolation
}

package() {
	cd $_name-$pkgver
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
