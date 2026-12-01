# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-entropack
pkgver=0.1.9
pkgrel=1
_commit=a483a3cb2186d9d844484889a5657654ed0f98d2
pkgdesc='CUDA tensor compression library for PyTorch'
arch=(x86_64)
url='https://github.com/modelscope/entropack'
license=('Apache-2.0')
depends=(
  'python'
  'python-pytorch-cuda>=2.10'
  'python-numpy>=1.23'
  'python-dahuffman>=0.4'
  'python-cupy>=14'
)
makedepends=('python-build' 'python-installer' 'python-setuptools>=77.0.3' 'python-wheel')
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('b5a28ca6457821e68c25955d41e98ff8bb41665bc0120d53816a4dd740b61c0e')

build() {
  cd "entropack-$_commit"
  python -m build --wheel --no-isolation
}

package() {
  cd "entropack-$_commit"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
