_pkgname=rhash
pkgname=mingw-w64-${_pkgname}
pkgver=1.4.6
pkgrel=1
pkgdesc="Utility for verifying hash sums of files (mingw-w64)"
arch=(any)
url=https://github.com/rhash/RHash
license=(0BSD)
depends=(mingw-w64-crt)
makedepends=(mingw-w64-gcc)
options=(
  !strip
  staticlibs
  !buildflags
)
source=(RHash-${pkgver}.tar.gz::https://github.com/rhash/RHash/archive/v${pkgver}.tar.gz)
b2sums=('15ee0bc55745937a3e2f7d7e7b4193a19691e2678cdbc0a2caf19f16a7742100174e283edfef0449854fd24624e708078877643ce062c3babbc9b57992f73b81')
_prefix=/usr
_srcdir="RHash-${pkgver}"
_architectures="i686-w64-mingw32 x86_64-w64-mingw32"

build() {
  for _arch in ${_architectures}; do
    cp -r "$_srcdir" build-${_arch} && pushd build-${_arch}
    ./configure \
        --cc=${_arch}-gcc \
        --ar=${_arch}-ar \
        --prefix=${_prefix}/${_arch} \
        --target=${_arch} \
        --extra-cflags="-D_FORTIFY_SOURCE=2 -O2 -pipe -fno-plt -fexceptions --param=ssp-buffer-size=4" \
        --extra-ldflags="-Wl,-O1,--sort-common,--as-needed -fstack-protector"
    make lib-shared lib-static
    popd
  done
}

package() {
  for _arch in ${_architectures}; do
    pushd "build-${_arch}"
    make install-lib-headers install-lib-shared install-lib-static DESTDIR="$pkgdir"
    ${_arch}-strip --strip-unneeded "$pkgdir/${_prefix}/${_arch}"/bin/*.dll
    ${_arch}-strip -g "$pkgdir/${_prefix}/${_arch}"/lib/*.a
    popd
  done
}
