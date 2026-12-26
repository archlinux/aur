# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=openvx
pkgver=1.3.2
pkgrel=1
pkgdesc='An open, royalty-free standard for cross platform acceleration of computer vision applications'
arch=('x86_64')
url='https://www.khronos.org/openvx/'
license=('Apache-2.0')
depends=(
    'glibc'
    'libgcc'
    'libstdc++')
makedepends=(
    'cmake'
    'git')
source=("git+https://github.com/KhronosGroup/OpenVX-sample-impl.git#branch=openvx_${pkgver}"
        'git+https://github.com/KhronosGroup/OpenVX-api-docs.git'
        'git+https://github.com/KhronosGroup/OpenVX-cts.git'
        'git+https://github.com/KhronosGroup/NNEF-Tools.git'
        'openvx.pc'
        '010-openvx-add-full-relro.patch')
sha256sums=('SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            '14d958d7ca8e399c0c29ec290bbabca04f441b9addcc9a4cda383f349e816ebd'
            '0ad62cfcb1b93bfc085f5895d31c89d469e07d4787e6adfe2e664c4418bf9b99')

prepare() {
    git -C OpenVX-sample-impl submodule init
    git -C OpenVX-sample-impl config --local submodule.api-docs.url "${srcdir}/OpenVX-api-docs"
    git -C OpenVX-sample-impl config --local submodule.cts.url "${srcdir}/OpenVX-cts"
    git -C OpenVX-sample-impl config --local submodule.kernels/NNEF-Tools.url "${srcdir}/NNEF-Tools"
    git -C OpenVX-sample-impl -c protocol.file.allow='always' submodule update
    
    patch -d OpenVX-sample-impl -Np1 -i "${srcdir}/010-openvx-add-full-relro.patch"
}

build() {
    export CFLAGS+=' -ffat-lto-objects'
    export CXXFLAGS+=' -ffat-lto-objects'
    cmake -B build -S OpenVX-sample-impl \
        -G 'Unix Makefiles' \
        -DBUILD_X64:STRING='1' \
        -DCMAKE_BUILD_TYPE:STRING='None' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DCMAKE_SKIP_INSTALL_RPATH:BOOL='YES' \
        -DOPENVX_CONFORMANCE_NEURAL_NETWORKS:BOOL='ON' \
        -DOPENVX_CONFORMANCE_NNEF_IMPORT:BOOL='OFF' \
        -DOPENVX_CONFORMANCE_VISION:BOOL='ON' \
        -DOPENVX_USE_ENHANCED_VISION:BOOL='ON' \
        -DOPENVX_USE_IX:BOOL='ON' \
        -DOPENVX_USE_NN:BOOL='ON' \
        -DOPENVX_USE_PIPELINING:BOOL='ON' \
        -DOPENVX_USE_S16:BOOL='ON' \
        -DOPENVX_USE_STREAMING:BOOL='ON' \
        -DOPENVX_USE_U1:BOOL='ON' \
        -DOPENVX_USE_USER_DATA_OBJECT:BOOL='ON' \
        -Wno-author
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -D -m644 openvx.pc -t "${pkgdir}/usr/lib/pkgconfig"
}
