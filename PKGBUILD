# Maintainer: lucas007 <lucaszhou007@163.com>

pkgname=python-xhshow
_name=xhshow
pkgver=0.2.0
pkgrel=1
pkgdesc='XHS (Xiaohongshu) API signature generator'
arch=('any')
url='https://github.com/cloxl/xhshow'
license=('MIT')
depends=('python' 'python-pycryptodome')
makedepends=('python-build' 'python-installer' 'python-hatchling' 'python-hatch-vcs')
source=("$_name-$pkgver.tar.gz::https://files.pythonhosted.org/packages/source/x/$_name/$_name-$pkgver.tar.gz")
sha512sums=('a4a7bab78ab2824e2605542020cdb39f0917c9c1fddd5c351ab725e6d891e4530f7456a23a2e700f43bc907e2226841e95cac1c2b09b36da632c16e18e0916f7')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
