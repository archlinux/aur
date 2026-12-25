# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgbase=cuda-tile-git
pkgname=(
    'cuda-tile-git'
    'python-cuda-tile-git')
pkgver=13.5.1.r0.g5c968ec
pkgrel=1
_nanobind_ver=2.15.0
pkgdesc='An MLIR-based intermediate representation and compiler infrastructure for CUDA kernel optimization (git version)'
arch=('x86_64')
url='https://github.com/NVIDIA/cuda-tile/'
license=('Apache-2.0 WITH LLVM-exception')
makedepends=(
    'cmake'
    'git'
    #'nanobind'
    'pybind11'
    'python'
    'robin-map'
    
    # for nanobind
    'eigen'
    'python-build'
    'python-installer'
    'python-scikit-build-core'
    'python-wheel')
checkdepends=(
    'python-pytest')
source=('git+https://github.com/NVIDIA/cuda-tile.git'
        'git+https://github.com/llvm/llvm-project.git'
        "https://github.com/wjakob/nanobind/archive/v${_nanobind_ver}/nanobind-${_nanobind_ver}.tar.gz")
sha256sums=('SKIP'
            'SKIP'
            '36c8760b3acb25643cd89d549782d8c67bd82ce54c6238608787c22a34fd490f')

prepare() {
    local _llvm_commit
    _llvm_commit="$(awk '/set\(LLVM_BUILD_COMMIT_HASH/ { sub(/\)/, ""); print $2 }' cuda-tile/cmake/IncludeLLVM.cmake)"
    
    git -C llvm-project config --local advice.detachedHead false
    git -C llvm-project checkout "$_llvm_commit"
    
    mkdir -p staging/lib/cmake
}

pkgver() {
    git -C cuda-tile describe --long --tags --abbrev='7' | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//'
}

build() {
    # nanobind >= 3.0.0 is not compatible with the internally used llvm version
    cd "nanobind-${_nanobind_ver}"
    SKBUILD_CMAKE_ARGS='-DCMAKE_BUILD_TYPE=None;-DNB_USE_SUBMODULE_DEPS=OFF' \
    python -m build --wheel --no-isolation
    python -m installer --destdir="${srcdir}/staging" --prefix='' dist/*.whl
    local _pyver
    _pyver="$(python -c 'import sys; print("%s.%s" %sys.version_info[:2])')"
    ln -sr "${srcdir}/staging/lib/python${_pyver}/site-packages/nanobind/cmake" "${srcdir}/staging/lib/cmake/nanobind"
    cd ..
    
    # NOTE: does not accept 'None' build type
    export CFLAGS+=' -ffat-lto-objects'
    export CXXFLAGS+=' -ffat-lto-objects'
    cmake -B build -S cuda-tile \
        -G 'Unix Makefiles' \
        -DCMAKE_BUILD_TYPE:STRING='Release' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DCUDA_TILE_ENABLE_BINDINGS_PYTHON:BOOL='ON' \
        -DCUDA_TILE_ENABLE_TESTING:BOOL='ON' \
        -DCUDA_TILE_USE_LLVM_SOURCE_DIR:PATH="${srcdir}/llvm-project" \
        -Dnanobind_DIR:PATH="${srcdir}/staging/lib/cmake/nanobind" \
        -Wno-author
    cmake --build build
}

check() {
    cmake --build build --target check-cuda-tile
}

package_cuda-tile-git() {
    depends=(
        'glibc'
        'libgcc'
        'libstdc++')
    provides=('cuda-tile')
    conflicts=('cuda-tile')
    options=('!emptydirs')
    
    DESTDIR="$pkgdir" cmake --install build
    install -D -m644 cuda-tile/LICENSE.txt -t "${pkgdir}/usr/share/licenses/${pkgname}"
    mv "${pkgdir}/usr/include/include"/cuda_tile{,-c} "${pkgdir}/usr/include"
    mv -f "${pkgdir}/usr/python_packages/cuda_tile" python-cuda-tile
    rm -r "${pkgdir}/usr"/{lib/objects-Release,src,third_party}
}

package_python-cuda-tile-git() {
    pkgdesc='Python bindings for cuda-tile (git version)'
    depends=(
        'glibc'
        'libgcc'
        'libstdc++'
        'python'
        'python-numpy'
        'python-typing_extensions')
    provides=('python-cuda-tile')
    conflicts=('python-cuda-tile')
    
    local _sitepkgs
    _sitepkgs="$(python -c 'import site; print(site.getsitepackages()[0])')"
    install -d -m755 "${pkgdir}${_sitepkgs}"
    mv python-cuda-tile "${pkgdir}${_sitepkgs}/cuda_tile"
    install -D -m644 cuda-tile/LICENSE.txt -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
