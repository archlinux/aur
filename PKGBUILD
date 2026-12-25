# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=oclgrind
pkgver=26.03.1
pkgrel=2
pkgdesc='OpenCL device simulator and debugger'
arch=('x86_64')
url='https://github.com/jrprice/Oclgrind'
license=('BSD-3-Clause')
depends=('clang' 'llvm-libs' 'libgcc' 'libstdc++' 'readline')
makedepends=('cmake' 'llvm')
optdepends=('ocl-icd: OpenCL ICD loader support')
conflicts=('oclgrind-git')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/jrprice/Oclgrind/archive/v${pkgver}.tar.gz"
        "llvm-23.patch")
sha256sums=('d21a705a2b71491b1505f34a50e14f9666516d1654c0e6745983408bb300e4c2'
            'b748208dc55323db7b387a13859eca4b032a836895fbf0a402c65cc5a35b29d9')

prepare() {
    cd "Oclgrind-${pkgver}"
    patch -Np1 -i "${srcdir}/llvm-23.patch"
}

build() {
    cmake -B build -S "Oclgrind-${pkgver}" \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_C_FLAGS="${CFLAGS} -ffile-prefix-map=${srcdir}/=" \
        -DCMAKE_CXX_FLAGS="${CXXFLAGS} -ffile-prefix-map=${srcdir}/=" \
        -DLIBDIR_SUFFIX=""
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="${pkgdir}" cmake --install build

    install -Dm644 "Oclgrind-${pkgver}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    install -Dm644 build/oclgrind.icd \
        "${pkgdir}/etc/OpenCL/vendors/oclgrind.icd"
}

latestver() {
    curl -s https://api.github.com/repos/jrprice/Oclgrind/releases/latest \
        | sed -n 's/.*"tag_name": "v\(.*\)".*/\1/p'
}
