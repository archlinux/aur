# Maintainer: yznnyz <yzniu1@gmail.com>
_module='samplerate'
pkgname=python-$_module
pkgver=0.2.4
pkgrel=1
pkgdesc="Python wrapper for libsamplerate based on pybind11 and NumPy"
url="https://github.com/tuxu/python-samplerate"
depends=('python' 'python-numpy' 'libsamplerate')
makedepends=('cmake' 'pybind11' 'python-build' 'python-installer' 'python-wheel' 'python-setuptools' 'python-setuptools-scm')
license=('MIT')
arch=('x86_64')
source=("https://files.pythonhosted.org/packages/cf/c9/d73630d0c4b85d19d4d1e936a5a87a727567a54a445119c6f46563df5627/samplerate-${pkgver}.tar.gz")
sha256sums=('c44dcb6fe680246f8f36588ba1f0fc7a0c5fbce710ad5e9b3812d88e8c39ac7d')

build() {
    cd "${srcdir}/${_module}-${pkgver}"
    SETUPTOOLS_SCM_PRETEND_VERSION="${pkgver}" \
    CMAKE_ARGS="-DCMAKE_POLICY_VERSION_MINIMUM=3.5" \
    python -m build --wheel --no-isolation --skip-dependency-check
}

package() {
    cd "${srcdir}/${_module}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
}
