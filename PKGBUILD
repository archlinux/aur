# Maintainer: Marco Julian Solanki <aur@solanki.mozmail.com>

pkgname='adaptivecpp-git'
pkgver=26.10.0.r4.g85e4aa8
pkgrel=1
pkgdesc='A modern, community-driven platform for C++-based heterogeneous programming models targeting CPUs and GPUs from all major vendors.'
arch=('x86_64')
url='https://github.com/AdaptiveCpp/AdaptiveCpp'
license=('BSD-2-Clause')
provides=("adaptivecpp=${pkgver}" 'opencl-clhpp' 'opencl-headers')
conflicts=('adaptivecpp' 'opencl-clhpp' 'opencl-headers')
source=("${pkgname}::git+${url}.git")
sha512sums=('SKIP')
_llvm_version_major=22

depends=(
    "clang${_llvm_version_major}"
    'cuda'
    'glibc'
    'hip-runtime-amd'
    'level-zero-loader'
    'libgcc'
    'libgomp'
    'libstdc++'
    "lld${_llvm_version_major}"
    "llvm${_llvm_version_major}"
    "llvm${_llvm_version_major}-libs"
    'numactl'
    'nvidia-utils'
    'ocl-icd'
    'openmp'
    'python'
)
makedepends=(
    'cmake'
    'git'
    'level-zero-headers'
    'rocm-llvm'
)


pkgver() {
    cd "${pkgname}" && git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cmake -Wno-dev \
        -B build \
        -S "${pkgname}" \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX='/usr' \
        -DCMAKE_SKIP_INSTALL_RPATH=YES \
        -DLLVM_ROOT="/usr/lib/llvm${_llvm_version_major}" \
        -DCUDAToolkit_ROOT=/opt/cuda \
        -DROCM_PATH=/opt/rocm \
        -DACPP_LLD_PATH="/usr/lib/llvm${_llvm_version_major}/bin/ld.lld" \
        -DACPP_COMPILER_FEATURE_PROFILE=full \
        -DWITH_CUDA_BACKEND=ON \
        -DWITH_ROCM_BACKEND=ON \
        -DWITH_LEVEL_ZERO_BACKEND=ON \
        -DWITH_OPENCL_BACKEND=ON \

    cmake --build build --parallel $(nproc)
}

package() {
    (cd build && DESTDIR="${pkgdir}" cmake --install .)
    install -Dm644 "${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    cd "${pkgdir}" && ln -svr usr/lib/hipSYCL/llvm-to-backend/*.so usr/lib
}
