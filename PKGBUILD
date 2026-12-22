# Maintainer: Davide Gerhard <rainbow@irh.it>

pkgname=freedv-backend
pkgver=2.0.0
pkgrel=1
pkgdesc="Digital Voice for Radio Amateurs - Backend"
arch=('x86_64' 'aarch64')
license=('BSD-2-Clause')
url="https://freedv.org/"
depends=('glibc' 'freedv-rade' 'rnnoise' 'yyjson' 'websocketpp' 'libebur128' 'libsamplerate')
makedepends=('cmake')
provides=('libfdv_reporting.so' 'libfdv_audio_pipeline.so' 'libfdv_util.so' 'libfdv_os_wrapper.so')
source=(
  "${pkgname}-${pkgver}.tar.gz::https://github.com/freedv/$pkgname/archive/refs/tags/v$pkgver.tar.gz"
)
sha512sums=('6297cb240264cf1d4403fa408c24de667df09c6df2e816f408749fc28770e6d795bb97c40a60210e68632ec6a09798086a53ab34b9bfde34a471c40774cbc559')

build() {
  cmake -B build -S "$pkgname-$pkgver" \
    -Wno-dev \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DFREEDV_BACKEND_SHARED=TRUE \
    -DFREEDV_BACKEND_SYSTEM_DEPS=TRUE \
    -DFREEDV_BACKEND_USE_SYSTEM_RADE=TRUE \
    -DFREEDV_BACKEND_USE_SYSTEM_RNNOISE=TRUE \
    -DFREEDV_BACKEND_USE_SYSTEM_YYJSON=TRUE \
    -DFREEDV_BACKEND_USE_SYSTEM_WEBSOCKETPP=TRUE

  make -C build
}

package() {
  make -C build DESTDIR="$pkgdir" install
  rm -rf "${pkgdir}/usr/share/doc/${pkgname}/LICENSES"
}
