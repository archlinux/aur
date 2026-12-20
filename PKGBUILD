# Maintainer: yznnyz <yzniu1@gmail.com>
pkgname=python-spafe
_name=spafe
pkgver=0.3.3
pkgrel=2
pkgdesc='Simplified Python Audio Features Extraction'
arch=('any')
url='https://github.com/SuperKogito/spafe'
license=('BSD-3-Clause')
depends=('python' 'python-numpy' 'python-scipy')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/3c/eb/86c0433f98b56870bd4a9548463ffa054302f01f6ca75151b7d364a1da7f/spafe-${pkgver}.tar.gz")
sha256sums=('fc3034d8d74a3034decdf91cf6c81a07f4f13518e84d1a49503da0263ba4e760')

prepare() {
  cd "${_name}-${pkgver}"
  printf 'numpy\nscipy\n' > requirements.txt
  sed -i "s/find_packages()/find_packages(exclude=['tests', 'tests.*'])/" setup.py
}

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
