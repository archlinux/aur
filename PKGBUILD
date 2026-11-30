# Maintainer: lucas007 <lucaszhou007@163.com>

pkgname=python-pyhumps
_name=pyhumps
pkgver=3.8.0
pkgrel=1
pkgdesc='Convert strings (and dictionary keys) between snake case, camel case and pascal case'
arch=('any')
url='https://github.com/nficano/humps'
license=('Unlicense')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-poetry-core')
source=("$_name-$pkgver.tar.gz::https://files.pythonhosted.org/packages/source/p/$_name/$_name-$pkgver.tar.gz")
sha512sums=('4fcb90c7c7219aad4ee49493904fe3bbcb4fbe989ed4ad7fded29ee022315d04abd16b7577e836f33c0365f8832bcdbd953d06348e66950dd3362c796004e095')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
