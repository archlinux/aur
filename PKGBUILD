# Maintainer: Amin Vakil <info AT aminvakil DOT com>

pkgname=python-spotipyfree
_name=${pkgname#python-}
pkgver=1.9.17
pkgrel=1
pkgdesc="A Spotipy-compatible wrapper using SpotAPI"
arch=('any')
url="https://pypi.org/project/spotipyFree/"
license=('MIT')
depends=('python' 'python-pymongo' 'python-spotapi')
makedepends=('python-build' 'python-installer' 'python-setuptools')
source=("https://files.pythonhosted.org/packages/source/${_name::1}/${_name}/${_name}-${pkgver}.tar.gz")
sha512sums=('9279b08d3539eae3f3f32ffaeb8ee2db7c4ac563210d8e847fbee21a1702b1eca4397ba299ce5604e07d7049e4bb9561af7395163a26b172321a40868ead29d1')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
