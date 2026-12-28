# Maintainer: Will Handley <wh260@cam.ac.uk>

# NVIDIA's CuTe DSL is published only as wheels; this one carries the MLIR
# dialect bindings and the iket profiler, shipped as a Python wheel.
pkgname=python-nvidia-cutlass-dsl-libs-base
_pypi=nvidia_cutlass_dsl_libs_base
pkgver=4.9.1
pkgrel=1
pkgdesc='NVIDIA CuTe DSL: MLIR bindings and profiler'
arch=('any')
url='https://pypi.org/project/nvidia-cutlass-dsl-libs-base/'
license=('LicenseRef-NVIDIA-Software-License-Agreement')
depends=('python' "python-nvidia-cutlass-dsl-libs-core")
makedepends=('python-installer')
options=('!strip' '!debug')
_py=py3-none-any
source=("https://files.pythonhosted.org/packages/35/0e/4e96998fcf5d5c333265576249ad08427f4fe255f0cdb966aee96056523f/${_pypi}-${pkgver}-${_py}.whl")
noextract=("${source[0]##*/}")
sha256sums=('96adb80dd9ef1d60c922e64543b0745ac33eea6b21852628ee104b1af1b9d31d')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir/${source[0]##*/}"
  install -Dm644 "$(find "$pkgdir" -path "*/${_pypi}-${pkgver}.dist-info/licenses/LICENSE")" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
