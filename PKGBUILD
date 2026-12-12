# Maintainer: PixelcrafterEXE <57109813+PixelcrafterEXE@users.noreply.github.com>

pkgname=python-refuse
_name=refuse
pkgver=0.0.4
pkgrel=1
pkgdesc="Cross-platform Python bindings for FUSE (libfuse 2) based on ctypes, a fork of fusepy"
arch=('any')
url="https://github.com/pleiszenburg/refuse"
license=('ISC')
depends=('python' 'fuse2')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
sha256sums=('b760e0711b3ed3b00621ce2ffead8f1bb838ffc66df559a64b46d74e2636e69a')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
