# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=python-zxing-cpp-bin
_name=zxing_cpp
pkgver=3.2.2
pkgrel=1
pkgdesc="Python bindings for zxing-cpp"
arch=('x86_64' 'aarch64')
url="https://github.com/zxing-cpp/zxing-cpp"
license=('Apache-2.0')
depends=(
  'python'
  'zxing-cpp'
)
makedepends=(
  'python-installer'
  'python-wheel'
)
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
_py=cp314
source_x86_64=("https://files.pythonhosted.org/packages/$_py/${_name::1}/$_name/${_name}-$pkgver-$_py-${_py}t-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl")
source_aarch64=("https://files.pythonhosted.org/packages/$_py/${_name::1}/$_name/${_name}-$pkgver-$_py-${_py}t-manylinux_2_26_aarch64.manylinux_2_28_aarch64.whl")
sha256sums_x86_64=('502b51f89772e382dc15a24e9b32940ed79eec1a338be66b38b01184b413ff80')
sha256sums_aarch64=('c6278d073d51d661f0ebee31cc418cbe63421da0227fe09ee291036ebe1882e6')

package() {
  python -m installer --destdir="$pkgdir" *.whl
}
