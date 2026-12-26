# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgbase=intel-metee-git
pkgname=('intel-metee-git' 'intel-metee-doc-git')
pkgver=6.2.6.r0.g15e9355
pkgrel=1
pkgdesc='Access library for Intel CSME HECI interface (git version)'
arch=('x86_64')
url='https://github.com/intel/metee/'
license=('Apache-2.0')
makedepends=(
    'cmake'
    'doxygen'
    'git'
    'graphviz')
source=('git+https://github.com/intel/metee.git')
sha256sums=('SKIP')

pkgver() {
    git -C metee describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//'
}

build() {
    # fix error: "_FORTIFY_SOURCE" redefined [-Werror]
    # note: upstream forces _FORTIFY_SOURCE=2
    export CFLAGS="${CFLAGS/-Wp,-D_FORTIFY_SOURCE=?/}"
    export CXXFLAGS="${CXXFLAGS/-Wp,-D_FORTIFY_SOURCE=?/}"
    
    cmake -B build -S metee \
        -G 'Unix Makefiles' \
        -DCMAKE_BUILD_TYPE:STRING='None' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DBUILD_DOCS:BOOL='ON' \
        -DBUILD_SHARED_LIBS:BOOL='ON' \
        -Wno-author
    cmake --build build
}

package_intel-metee-git() {
    depends=('glibc')
    provides=('intel-metee')
    conflicts=('intel-metee')
    
    DESTDIR="${pkgdir}" cmake --install build
    mv "${pkgdir}/usr/share/doc" .
}

package_intel-metee-doc-git() {
    pkgdesc="$(sed 's/(\(git\)/(documentation; \1/' <<< "$pkgdesc")"
    arch=('any')
    provides=('intel-metee-doc')
    conflicts=('intel-metee-doc')
    
    install -d -m755 "${pkgdir}/usr/share"
    mv doc "${pkgdir}/usr/share"
}
