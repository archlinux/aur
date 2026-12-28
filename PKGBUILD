# Maintainer: Will Handley <wh260@cam.ac.uk>

# NVIDIA's CuTe DSL (the `cutlass` Python module, pinned by SGLang as
# nvidia-cutlass-dsl[cu13]). NVIDIA publishes it only as wheels: this
# metapackage installs the path file that puts the DSL on sys.path and
# pulls in the CUDA 13 build. Upstream's metadata also requires the CUDA 12
# build unconditionally; it is not packaged, so `pip check` reports it.
pkgname=python-nvidia-cutlass-dsl
_pypi=nvidia_cutlass_dsl
pkgver=4.9.1
pkgrel=1
pkgdesc='NVIDIA CuTe DSL (the cutlass Python module), CUDA 13 build'
arch=('any')
url='https://pypi.org/project/nvidia-cutlass-dsl/'
license=('LicenseRef-NVIDIA-Software-License-Agreement')
depends=('python' "python-nvidia-cutlass-dsl-libs-base" "python-nvidia-cutlass-dsl-libs-cu13")
makedepends=('python-installer')
source=("https://files.pythonhosted.org/packages/bb/bd/c1702e2fa7fd6be10f147880ee848e47ae81447ff3d13fbb524151feb9d6/${_pypi}-${pkgver}-py3-none-any.whl")
noextract=("${source[0]##*/}")
sha256sums=('e14b7b59dd8dd43f01e73a3b82d88a51020af5a37f209ff25777591bab26e9e4')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir/${source[0]##*/}"
  install -Dm644 "$(find "$pkgdir" -path "*/${_pypi}-${pkgver}.dist-info/licenses/LICENSE")" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
