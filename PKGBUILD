# Maintainer: yuhldr <yuhldr@qq.com>

pkgname=('python-seekpath')
pkgver=2.2.2
pkgrel=1
pkgdesc="A module to obtain and visualize k-vector coefficients and obtain band paths in the Brillouin zone of crystal structures"
arch=('any')
url="https://github.com/materialscloud-org/seekpath"
license=('MIT')
depends=("python-numpy" "python-packaging" "spglib>=1.14.1")
optdepends=("python-scipy")
makedepends=(
    'python-build'
    'python-installer'
    "python-flit-core>=3.4"
    "python-flit-core<5"
)
source=("seekpath-$pkgver.tar.gz::${url}/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('27f000678ba43f3fc5523eb9811d4e0470bb61cab520cc55120c87be3047a9b4')

prepare() {
  # Allow the flit-core 4 series shipped by Arch.
  sed -i "s/flit_core >=3.4,<4/flit_core >=3.4,<5/" "$srcdir/seekpath-$pkgver/pyproject.toml"
}

build() {
  cd "$srcdir"/seekpath-$pkgver/
  rm -rf dist
  python -m build --wheel --no-isolation
}


package() {
  cd "$srcdir"/seekpath-$pkgver/
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}