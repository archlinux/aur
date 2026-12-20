# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=eckit
pkgver=2.6.0
pkgrel=1
pkgdesc="ECMWF C++ toolkit for tools and applications, with geometry, codec and SQL libraries"
arch=('x86_64' 'aarch64')
url="https://github.com/ecmwf/eckit"
license=('Apache-2.0')
depends=('bzip2' 'cblas' 'curl' 'gcc-libs' 'glibc' 'lapack' 'libaec' 'libzip' 'lz4' 'ncurses'
         'openmpi' 'snappy' 'util-linux-libs' 'xxhash')
makedepends=('bison' 'cmake' 'ecbuild' 'eigen' 'flex')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz"
        "flex-string-literals.patch")
sha256sums=('5fa70de5a2057cf7fa9fe561f06011c3e6987ec3ef2728f004577047002b0a60'
            '764ca62cd54fa2af25ada528d1d4f7c3c98f9984223fc19b2d7d139486709a09')

prepare() {
  # Recent flex changes yytext while a rule reads more input, which cut SQL strings to one character
  patch -d "${pkgname}-${pkgver}" -Np1 -i "${srcdir}/flex-string-literals.patch"
}

build() {
  cmake -B build -S "${pkgname}-${pkgver}" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DINSTALL_LIB_DIR=lib \
    -DENABLE_MKL=OFF \
    -DENABLE_OPENFAM=OFF
  cmake --build build
}

check() {
  # the excluded tests download files from the internet
  OMPI_MCA_rmaps_base_oversubscribe=1 ctest --test-dir build --output-on-failure \
    -E 'eckit_test_(cache_download|easycurl_redirect|geo_(cache$|grid_fesom))'
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  install -Dm644 "${pkgname}-${pkgver}"/README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "${pkgname}-${pkgver}"/{LICENSE,NOTICE} "${pkgname}-${pkgver}"/LICENSES/* \
    -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
