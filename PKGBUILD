# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=python-zxing-cpp-bin
_name=zxing_cpp
pkgver=3.2.3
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
sha256sums_x86_64=('dcb5a4f04b9e4afdf485b5a5f7c4a427df52ff3081da1df8422055a53b0ddbf9')
sha256sums_aarch64=('c0c1404fc1a05d95cd2703676a80db363d007c1b00cea4d6d40956aa57e37411')

package() {
  python -m installer --destdir="$pkgdir" *.whl
}
