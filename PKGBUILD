# Maintainer: Torleif Skår <torleif.skaar AT gmail DOT com>
_pkgname=strumpack
pkgname="${_pkgname}-git"
pkgver=8.1.0.r48.g7b3fdd8
pkgrel=1
pkgdesc="Library providing linear algebra routines and linear system solvers for spare and for dense rank-structured linear systems."
arch=('x86_64')
url="https://github.com/pghysels/STRUMPACK"
license=('LicenseRef-Custom')
depends=(
    'scotch'
    'parmetis'
    'butterflypack'
    'scalapack'
    'lapack'
    'openblas'
    'libgomp'
    'libgfortran'
    'libgcc'
    'libstdc++'
    'openmpi'
    'openmp'
    'glibc'
)
makedepends=(
    'git'
)
checkdepends=()
optdepends=(
    'python: For Python API usage'
    'python-numpy: For Python API usage'
    'python-scikit-base: For Python API usage'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=(
    "${_pkgname}::git+${url}"
)
b2sums=('SKIP')
options=()

pkgver() {
    cd "${_pkgname}"
    (
        set -o pipefail
        git describe --long --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
        printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
    )
}

build() {
    local cmake_options=(
        -B build
        -S ${_pkgname}
        -W no-author
        -D CMAKE_BUILD_TYPE=None
        -D BUILD_SHARED_LIBS=ON
        -D CMAKE_PREFIX_PATH=/usr
        -D CMAKE_INSTALL_PREFIX=/usr
        -D CMAKE_INSTALL_INCLUDEDIR="include/${_pkgname}"
    )

    local strumpack_opts=(
        -D STRUMPACK_USE_MPI=ON
        -D STRUMPACK_USE_OPENMP=ON
        # Third party opts
        -D TPL_ENABLE_PARMETIS=ON
        -D TPL_ENABLE_SCOTCH=ON
        -D TPL_ENABLE_PTSCOTCH=ON
        -D TPL_ENABLE_BPACK=ON
        # GPU
        -D TPL_ENABLE_SLATE=OFF
        -D TPL_ENABLE_MAGMA=OFF
        # Vendor specific
        -D STRUMPACK_USE_CUDA=OFF
        -D STRUMPACK_USE_HIP=OFF
        -D STRUMPACK_USE_SYCL=OFF
    )

    local strumpack_deps=(
        # Use Lapack/BLAS/Scalapack from OpenBlas by default
        -D TPL_LAPACK_LIBRARIES=/usr/lib/liblapack.so
        -D TPL_BLAS_LIBRARIES=/usr/lib/libblas.so
        -D TPL_SCALAPACK_LIBRARIES=/usr/lib/libscalapack.so
    )
    cmake \
        "${cmake_options[@]}" \
        "${strumpack_opts[@]}" \
        "${strumpack_deps[@]}"
    cmake --build build
    
}

# check() {
#   local excluded_tests=""
#   local ctest_flags=(
#     --test-dir build
#     # show the stdout and stderr when the test fails
#     --output-on-failure
#     # exclude problematic tests
#     --exclude-regex "$excluded_tests"
#   )
#   ctest "${ctest_flags[@]}"
# }

package() {
    DESTDIR="$pkgdir/" cmake --install build
    install -Dm644 "${_pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim: set ts=4 sw=4 et:
