# Maintainer: Karl-Felix Glatzer <karl.glatzer@gmx.de>
# Contributor: Levente Polyak <anthraxx[at]archlinux[dot]org>
# Contributor: Anatol Pomozov <anatol.pomozov@gmail.com>

pkgname=mingw-w64-cmocka
pkgver=2.0.4
pkgrel=1
pkgdesc='Elegant unit testing framework for C with support for mock objects (mingw-w64)'
arch=('any')
url='https://cmocka.org/'
license=('Apache-2.0')
depends=('mingw-w64-crt')
makedepends=('mingw-w64-gcc' 'mingw-w64-cmake' 'mingw-w64-wine')
options=(!strip !buildflags staticlibs !debug)
source=("https://cmocka.org/files/${pkgver%.*}/cmocka-${pkgver}.tar.xz"{,.asc}
        'cmake.patch')
sha512sums=('41aa9be402886145488c0dcb5465d3c0210c60a231a63bd8123e67c0aea5cb8a1a55e0fcb54f6337e6ca588b694387cd0e76996d6d9d559294b380494c7188da'
            'SKIP'
            'a7e862f1b68ee72a10c6820c3739e01eab0cef8d4014b605ea1c14d4869891b854197ba8ee823a12e886c232bf117d028904e737a0597eca48d1072330bfa00d')
validpgpkeys=('8DFF53E18F2ABC8D8F3C92237EE0FC4DCC014E3D') # Andreas Schneider <asn@cryptomilk.org>
_architectures="${MINGW_W64_ARCHS:-x86_64-w64-mingw32}"

prepare() {
  cd "${srcdir}/cmocka-${pkgver}"

  patch -Np1 -i "${srcdir}"/cmake.patch
}

build() {
  for _arch in ${_architectures}; do
    WINEPATH="/usr/${_arch}/bin" ${_arch}-cmake \
      -S cmocka-${pkgver} \
      -B "${srcdir}"/build-${_arch} \
      -DCMAKE_CROSSCOMPILING=TRUE \
      -DBUILD_STATIC_LIB=TRUE \
      -DWITH_STATIC_LIB=TRUE \
      -DBIN_INSTALL_DIR="/usr/${_arch}/bin" \
      -DTARGET_SYSTEM_EMULATOR=${_arch}-wine \
      -Wno-dev \
      -DUNIT_TESTING=ON
    cmake --build "${srcdir}"/build-${_arch}
  done
}

check() {
  # some tests require XDG_RUNTIME_DIR to be set
  if [ -z "$XDG_RUNTIME_DIR" ]
  then
    export XDG_RUNTIME_DIR="/run/user/$(id -u)"
  fi

  for _arch in ${_architectures}; do
    WINEDEBUG=-all ctest --test-dir "${srcdir}"/build-${_arch} --output-on-failure
  done
}

package() {
  for _arch in ${_architectures}; do
    DESTDIR="${pkgdir}" cmake --install "${srcdir}"/build-${_arch}

    mv "${pkgdir}"/usr/${_arch}/lib/libcmocka-static.a "${pkgdir}"/usr/${_arch}/lib/libcmocka.a

    ${_arch}-strip --strip-unneeded "${pkgdir}"/usr/${_arch}/bin/*.dll
    ${_arch}-strip -g "${pkgdir}"/usr/${_arch}/lib/*.a
  done
}

# vim: ts=2 sw=2 et:
