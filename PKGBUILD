# Maintainer: Caleb Maclennan <caleb@alerque.com>
# Contributor: Mumulhl <mumulhl@duck.com>

pkgname=python-giturlparse
_pyname=giturlparse
pkgver=0.17.0
pkgrel=1
pkgdesc='A Git URL parsing module (supports parsing and rewriting)'
url="https://github.com/nephila/$_pyname"
license=(Apache-2.0)
arch=(any)
depends=(python)
makedepends=(python-{build,installer,wheel}
             python-setuptools)
_archive="$_pyname-$pkgver"
source=("$url/archive/refs/tags/$pkgver/$_archive.tar.gz")
sha256sums=('643b532dc78e39a96815fb89a45af85b39d054bf57b78accb85c2f794af71516')

build() {
	cd "$_archive"
	python -m build -wn
}

package() {
	cd "$_archive"
	python -m installer -d "$pkgdir" dist/*.whl
}
