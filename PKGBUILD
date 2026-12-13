# Maintainer: pingplug < aur at pingplug dot me >
# Contributor: Maxime Gauduin < alucryd at archlinux dot org >
# Contributor: PelPix < kylebloss at pelpix dot info >
# Contributor: DrZaius < lou at fakeoutdoorsman dot com >

_architectures="i686-w64-mingw32 x86_64-w64-mingw32"

pkgname=mingw-w64-libfdk-aac
pkgver=3.0.0
pkgrel=1
pkgdesc="Fraunhofer FDK AAC codec library (mingw-w64)"
arch=('any')
url="https://sourceforge.net/projects/opencore-amr/"
license=('custom')
depends=('mingw-w64-crt')
makedepends=('mingw-w64-configure')
options=('!strip' 'staticlibs' '!buildflags')
source=("https://downloads.sourceforge.net/opencore-amr/fdk-aac-${pkgver}.tar.gz"
        "0001-fix-i686-gcc-no-sse.patch")
sha256sums=('70b95857b958fb8f794489307a87845dde4cc1fcea060f3f29f40e4b2fe16c82'
            'fa8eb627bafae53cfd1bdbb2b68729a006e0842ad0e8b0b19c14327434d55c56')

prepare() {
  cd "${srcdir}/fdk-aac-${pkgver}"
  patch -Np1 -i "${srcdir}/0001-fix-i686-gcc-no-sse.patch"
}

build() {
  cd "${srcdir}/fdk-aac-${pkgver}"
  for _arch in ${_architectures}; do
    mkdir -p build-${_arch} && pushd build-${_arch}
    ${_arch}-configure
    make
    popd
  done
}

package () {
  cd "${srcdir}/fdk-aac-${pkgver}"
  for _arch in ${_architectures}; do
    pushd "build-${_arch}"
    make DESTDIR="${pkgdir}" install
    find "${pkgdir}/usr/${_arch}" -name '*.dll' | xargs -rtl1 ${_arch}-strip -x
    find "${pkgdir}/usr/${_arch}" -name '*.a' -o -name '*.dll' | xargs -rtl1 ${_arch}-strip -g
    popd
  done
  install -dm 755 "${pkgdir}"/usr/share/licenses/${pkgname}
  install -m 644 NOTICE "${pkgdir}"/usr/share/licenses/${pkgname}/
}

# vim:set ts=2 sw=2 et:
