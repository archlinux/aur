# Maintainer: Daniel Bershatsky <bepshatsky@yandex.ru>

pkgname=('python-mpi4jax' 'python-mpi4jax-cuda' 'python-mpi4jax-sycl')
_pkgname=${pkgname#python-}
pkgver=0.9.1.post3
pkgrel=1
pkgdesc='Zero-copy MPI communication of JAX arrays'
arch=('x86_64')
url='https://github.com/mpi4jax/mpi4jax'
license=('MIT')
groups=('jax-ml')
depends=('openmpi' 'python-jax' 'python-numpy' 'python-mpi4py')
makedepends=(
    'cuda'
    'intel-oneapi-compiler-dpcpp-cpp-runtime'
    'nanobind>=2.0.0'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'variant_test.py')
sha256sums=('42d3be2c797feca23319dc524ea1a0021456a19080936a69561590a3e5e23e24'
            '099e69744d8101c9eb4abd91e2cb29645d95ffb7d502c2a247f50530566a1a10')

prepare() {
    cd "$_pkgname-$pkgver"
    # Setuptools can otherwise reuse extensions from an earlier build.
    rm -rf build dist
}

build() {
    cd "$_pkgname-$pkgver"
    PATH="/opt/cuda/bin:$PATH" CUDA_PATH=/opt/cuda python -m build -nw

    # Upstream only warns when an accelerator is missing. Require all three.
    local bridge="$_pkgname/_src/xla_bridge"
    bsdtar -tf dist/*.whl "$bridge"/mpi_xla_bridge_{cpu,cuda,xpu}'.*.so'

    # Repack each variant so its wheel RECORD lists only the installed files.
    local variant dir
    for variant in cpu cuda sycl; do
        dir="dist/$variant/$_pkgname-$pkgver"
        python -m wheel unpack -d "dist/$variant" dist/*.whl
        if [[ $variant != cuda ]]; then
            rm "$dir/$bridge"/mpi_xla_bridge_cuda.*.so
        fi
        if [[ $variant != sycl ]]; then
            rm "$dir/$bridge"/mpi_xla_bridge_xpu.*.so
        fi
        python -m wheel pack -d "dist/$variant" "$dir"
    done
}

check() {
    cd "$_pkgname-$pkgver/dist"
    local variant
    for variant in cpu cuda sycl; do
        JAX_PLATFORMS=cpu PYTHONPATH="$PWD/$variant/$_pkgname-$pkgver" \
            python -B "$srcdir/variant_test.py" "$variant"
    done
}

_package_python() {
    cd "$_pkgname-$pkgver"
    install -Dm 644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    python -m installer --destdir="$pkgdir" "dist/$1/"*.whl
}

package_python-mpi4jax() {
    pkgdesc="${pkgdesc}"
    provides=('python-mpi4jax')
    conflicts=('python-mpi4jax')

    _package_python cpu
}

package_python-mpi4jax-cuda() {
    pkgdesc="${pkgdesc} (with CUDA)"
    depends+=('cuda')
    provides=('python-mpi4jax')
    conflicts=('python-mpi4jax')

    _package_python cuda
}

package_python-mpi4jax-sycl() {
    pkgdesc="${pkgdesc} (with SYCL)"
    depends+=('intel-oneapi-compiler-dpcpp-cpp-runtime-libs')
    provides=('python-mpi4jax')
    conflicts=('python-mpi4jax')

    _package_python sycl
}
