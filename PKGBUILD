# Maintainer:  Misaka13514 <Misaka13514 at gmail dot com>
# Contributor: Felix Yan <felixonmars@archlinux.org>

pkgname=python-pipreqs
pkgver=0.6.0
pkgrel=1
pkgdesc="Pip requirements.txt generator based on imports in project"
url="https://github.com/bndr/pipreqs"
license=('Apache-2.0')
arch=('any')
depends=('python' 'python-docopt' 'python-yarg' 'python-requests')
makedepends=('python-setuptools' 'python-build' 'python-installer' 'python-wheel' 'python-poetry-core')
optdepends=('jupyter-nbconvert: for scanning jupyter notebooks')
checkdepends=('jupyter-nbconvert')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha512sums=('36ecc64c878151064fc3502e57c42a7f765edd5b1db75927d49ff4a2c30e141191dbb6da0d0dcc17363b0f35de85bf83aa9953314f52820d62d0027000290cd2')

build() {
  cd pipreqs-$pkgver
  python -m build --wheel --no-isolation
}

check() {
  cd pipreqs-$pkgver
  python -m unittest -v
}

package() {
  cd pipreqs-$pkgver
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
