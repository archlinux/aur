# Maintainer: Will Handley <wh260@cam.ac.uk>

# NVIDIA's CuTe DSL is published only as wheels; this one carries the CUDA 13
# build of its compiler extension and runtime library, compiled for the
# current CPython. The runtime loads libcuda and the compiler runs ptxas.
pkgname=python-nvidia-cutlass-dsl-libs-cu13
_pypi=nvidia_cutlass_dsl_libs_cu13
pkgver=4.9.1
pkgrel=1
pkgdesc='NVIDIA CuTe DSL: compiler and runtime for CUDA 13'
arch=('x86_64')
url='https://pypi.org/project/nvidia-cutlass-dsl-libs-cu13/'
license=('LicenseRef-NVIDIA-Software-License-Agreement')
depends=('python' "python-nvidia-cutlass-dsl-libs-base" 'cuda' 'nvidia-utils')
makedepends=('python-installer')
options=('!strip' '!debug')
_py=cp314-cp314-manylinux_2_28_x86_64
source=("https://files.pythonhosted.org/packages/d5/b9/a49a3bb807b8a45d5c92d5e2fb341c740662a3de9bd9661dcbf80cf1e350/${_pypi}-${pkgver}-${_py}.whl")
noextract=("${source[0]##*/}")
sha256sums=('6d0aeec0ab6abbeda8eb1097a04442d7292376be2a7e85e4a9aa4076ca05dab9')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir/${source[0]##*/}"
  install -Dm644 "$(find "$pkgdir" -path "*/${_pypi}-${pkgver}.dist-info/licenses/LICENSE")" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
