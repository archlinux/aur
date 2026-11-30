# Maintainer : Karl-Felix Glatzer <karl[dot]glatzer[at]gmx[dot]de>
# Contributor: Jelle van der Waa <jelle@archlinux.org>

pkgname=mingw-w64-cjson
_pkgname=cjson
pkgver=1.7.19
pkgrel=1
pkgdesc="Ultralightweight JSON parser in ANSI C"
arch=(any)
license=("MIT")
depends=("mingw-w64-crt")
options=(!strip !buildflags staticlibs !debug)
makedepends=("mingw-w64-cmake" "mingw-w64-gcc" "mingw-w64-wine")
url="https://github.com/DaveGamble/cJSON"
source=("$_pkgname-$pkgver.tar.gz::https://github.com/DaveGamble/cJSON/archive/v$pkgver.tar.gz"
	"c89-warning-fix.patch"
	"tests-wine.patch")
sha512sums=('7b22bdd05b8e0bf8b24ab79db128dbab9f8c2c167f4b1d3073922b8ff1e0f0e8917322283d6d4091002f014f42692984f4f641761f05965d3b66fb3eca14dc46'
            'f0d0f5e8e291b820b2ab1f80ce2166f93478b4ffc36fad683b92221cec0f2c7d1367006307106b89132578a1812ebadd1b098278d1e35b4e4d97743fdd30839f'
            '5e2f62b846cf3a5e7d752c5a28a24243c5fff7cd81e824a3f967e8cb18372eef2bb92f88d08f4645e5de31ca77187b2f1699d2a0cf2f816bcae9abede7ff2fde')
_architectures="${MINGW_W64_ARCHS:-x86_64-w64-mingw32}"

prepare() {
  cd "${srcdir}/cJSON-${pkgver}"

  patch -Np1 -i "${srcdir}/c89-warning-fix.patch"
  patch -Np1 -i "${srcdir}/tests-wine.patch"
}

build() {
  for _arch in ${_architectures}; do
    # -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib
    ${_arch}-cmake -B build-${_arch} -S "cJSON-${pkgver}" -DENABLE_CJSON_UTILS=On \
            -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DBUILD_SHARED_AND_STATIC_LIBS=On
    make -C build-${_arch}
  done
}

check() {
  export NEED_WINE=1
  export WINEDEBUG=-all
  for _arch in ${_architectures}; do
    # add build dir to winepath as the contained
    # dlls are required by the tests
    export WINEPATH="/usr/${_arch}/bin;${srcdir}/build-${_arch}"
    make -C build-${_arch} check
  done
}

package() {
  for _arch in ${_architectures}; do
    make -C build-${_arch} DESTDIR="${pkgdir}" install
  done
  install -Dm644 "$srcdir/cJSON-$pkgver/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
