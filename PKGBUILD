# Maintainer: Will Handley <wh260@cam.ac.uk>

# NVIDIA's CuTe DSL is published only as wheels; this is the pure-Python
# front end (the `cutlass` package on sys.path once nvidia-cutlass-dsl's
# path file is installed).
pkgname=python-nvidia-cutlass-dsl-libs-core
_pypi=nvidia_cutlass_dsl_libs_core
pkgver=4.9.1
pkgrel=1
pkgdesc='NVIDIA CuTe DSL: Python front end'
arch=('any')
url='https://pypi.org/project/nvidia-cutlass-dsl-libs-core/'
license=('LicenseRef-NVIDIA-Software-License-Agreement')
depends=('python' 'python-cuda-bindings' 'python-packaging' 'python-numpy' 'python-protobuf' 'python-typing_extensions')
makedepends=('python-installer')
source=("https://files.pythonhosted.org/packages/2c/2c/4748fa9fce650f073009ea7118cd4c5ae45e4254520725a4bb825ec035cf/${_pypi}-${pkgver}-py3-none-any.whl")
noextract=("${source[0]##*/}")
sha256sums=('28e607465f0edc85e73dbcacb3c54d2fb2939f6cbfcbe33cc10035d6b759f4b7')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir/${source[0]##*/}"
  install -Dm644 "$(find "$pkgdir" -path "*/${_pypi}-${pkgver}.dist-info/licenses/LICENSE")" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
