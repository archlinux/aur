# Maintainer: Do1e <https://aur.archlinux.org/account/Do1e>

pkgname=python-njulogin
pkgver=5.1.3
pkgrel=1
pkgdesc="The Nanjing University login module, which can be used to login to the various campus web sites"
arch=('any')
url='https://github.com/Do1e/NJUlogin'
license=('MIT')
depends=(
  'python>=3.10'
  'python-requests>=2.32.0'
  'python-numpy>=2.0.0'
  'python-opencv>=4.10.0'
  'python-lxml>=5.3.0'
  'python-pycryptodome>=3.21.0'
  'python-cryptography>=43.0.0'
  'python-qrcode>=8.2'
)
makedepends=(
  'uv'
  'python-installer'
)

source=("$pkgname-$pkgver.tar.gz::https://files.pythonhosted.org/packages/be/45/f73293d21a18c3d236ecf607b453094f1d53302f65da22434213974feee2/njulogin-5.1.3.tar.gz")
sha256sums=('ac030b17f5d893caa9bfb544cfd69987448e7937590919e2ddc5254ad48f805c')

build() {
  cd "njulogin-$pkgver"
  uv build
}

package() {
  cd "njulogin-$pkgver"
  PYTHONHASHSEED=0 python -m installer --destdir="$pkgdir/" dist/*.whl
  install -D -m644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
