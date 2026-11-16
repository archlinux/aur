# Maintainer: Karl-Felix Glatzer <karl.glatzer@gmx.de>
# Contributor: Felix Yan <felixonmars@archlinux.org>

pkgname=mingw-w64-libmodplug
_pkgname=libmodplug
pkgver=0.8.9.2
pkgrel=1
pkgdesc="A MOD playing library (mingw-w64)"
arch=('any')
url="https://github.com/Konstanty/libmodplug"
license=('LicenseRef-PublicDomain')
depends=('mingw-w64-crt')
options=('!strip' '!buildflags' 'staticlibs' '!debug')
makedepends=('mingw-w64-gcc' 'mingw-w64-configure' 'git')
source=(git+https://github.com/Konstanty/libmodplug.git#tag=v${pkgver}
        libmodplug-0.8.9.0-no-fast-math.patch)
sha256sums=('cf35b5b5a9b504a7fbf3d5b28fb096e2e9d015a20c9cebec372c41c7d6bd277f'
            '24b97252803b39546199715158ab1d61616755c6c9756f8b2b9b1948477ce4ed')
_architectures="${MINGW_W64_ARCHS:-x86_64-w64-mingw32}"

prepare() {
  cd ${_pkgname}
  # Avoid invalid floating-point operations in consumers (FS#76950).
  patch -Np1 -i ../libmodplug-0.8.9.0-no-fast-math.patch
  autoreconf -vfi
}

build() {
  for _arch in ${_architectures}; do
    mkdir -p ${srcdir}/${_pkgname}/build-${_arch} && cd ${srcdir}/${_pkgname}/build-${_arch}

    export LDFLAGS="-lssp"

    ${_arch}-configure
    make
  done
}

package() {
  for _arch in ${_architectures}; do
    cd ${srcdir}/${_pkgname}/build-${_arch}
    make DESTDIR="${pkgdir}" install

    ${_arch}-strip -x -g ${pkgdir}/usr/${_arch}/bin/*.dll
    ${_arch}-strip -g ${pkgdir}/usr/${_arch}/lib/*.a
  done

  install -D -m644 ${srcdir}/${_pkgname}/COPYING ${pkgdir}/usr/share/licenses/${pkgname}/LICENSE
}
# vim:set ts=2 sw=2 et:
