# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-entropack
pkgver=0.1.10
pkgrel=1
_commit=230b0e731ab1ada5095c474252a5853173ad0eda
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
sha256sums=('7356d0bece0274a73cde0a0c0b0e0365801f35ea504949da649bf82da07ca6a9')

build() {
  cd "entropack-$_commit"
  python -m build --wheel --no-isolation
}

package() {
  cd "entropack-$_commit"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
