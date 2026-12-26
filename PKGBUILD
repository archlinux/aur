# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=intel-opencl-clang-git
pkgver=23.1.0.r21.gde3a5373
pkgrel=1
pkgdesc='Wrapper library around clang that can compile OpenCL C kernels to SPIR-V modules (git version)'
arch=('x86_64')
url='https://github.com/intel/opencl-clang/'
license=('Apache-2.0 WITH LLVM-exception')
depends=(
    'clang-libs'
    'glibc'
    'libgcc'
    'libstdc++'
    'llvm-libs'
    'spirv-llvm-translator')
makedepends=(
    'clang'
    'cmake'
    'git'
    'llvm')
provides=('intel-opencl-clang' 'opencl-clang-git')
conflicts=('intel-opencl-clang' 'opencl-clang-git')
replaces=('opencl-clang-git')
source=('git+https://github.com/intel/opencl-clang.git')
sha256sums=('SKIP')

_get_llvm_ver() {
    clang --version | awk '/clang[[:space:]]version/ { print $3 }'
}

prepare() {
    local _llvmver
    _llvmver="$(_get_llvm_ver)"
    
    git -C opencl-clang config --local advice.detachedHead false
    git -C opencl-clang checkout "ocl-open-${_llvmver%%.*}0"
}

pkgver() {
    if ! git -C opencl-clang describe --long --tags >/dev/null 2>&1
    then
        git -C opencl-clang checkout main --quiet
    fi
    
    git -C opencl-clang describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//'
    
    if [ "$(git -C opencl-clang branch --show-current)" = 'main' ]
    then
        local _llvmver
        _llvmver="$(_get_llvm_ver)"
        
        git -C opencl-clang checkout "ocl-open-${_llvmver%%.*}0" --quiet
    fi
}

build() {
    local _llvmver
    _llvmver="$(_get_llvm_ver)"
    
    cmake -B build -S opencl-clang \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DLLVM_NO_DEAD_STRIP:BOOL='ON' \
        -DLLVMSPIRV_INCLUDED_IN_LLVM:BOOL='OFF' \
        -DPREFERRED_LLVM_VERSION:STRING="$_llvmver" \
        -DSPIRV_TRANSLATOR_DIR:PATH='/usr' \
        -Wno-author
    make -C build
}

package() {
    make -C build DESTDIR="$pkgdir" install
    install -D -m644 opencl-clang/LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
