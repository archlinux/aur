# Maintainer: Evan Chen <evan@evanchen.cc>

pkgname=tsqx
_name=tsqx
pkgver=2.0.0
pkgrel=1
pkgdesc='Asymptote pre-processor for Euclidean geometry diagrams'
arch=(any)
url=https://github.com/vEnhance/tsqx
license=(MIT)
depends=(python)
makedepends=(python-build python-installer python-hatchling)
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz"
  LICENSE)

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
b2sums=('5eb550b04c4c0ea4f6cfdc2c1d1323aab162374af157b88d5e9b8c9af9cea833a64361be3cbaaafb2b23699ff11103361da3f1396710b50102ba57dfd290849b'
        '3ea48a19bf9b3ed6184f7b244fc2cf37e9a6328cb5af2895e3f55a7e18df54c009b93a205821ca1b50c8747711fec04cdbecbe08613965aa6112f0de30fbc681')
