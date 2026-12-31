pkgname=wsjtz-bin
pkgver=2.0.24
pkgrel=1
pkgdesc="Precompiled WSJT-Z (fork of WSJT-X with automation features)"
arch=('x86_64')
url="https://github.com/sq9fve/wsjt-z"
license=('GPL3')
provides=('wsjtz' 'wsjtx')
conflicts=('wsjtz' 'wsjtx')
source_x86_64=("https://github.com/simona70/wsjtz-bin-releases/releases/download/v2.0.24-1/wsjtz-bin-2.0.24-1-x86_64.tar.zst")
sha256sums_x86_64=('f484be5c3e2bcf67616689cb0b8d7f8dfc33bb29306cf6f90110af1d292fa77f')
depends=(
    'boost-libs'
    'fftw'
    'gcc-libs'
    'hamlib'
    'libpng'
    'libpulse'
    'libusb'
    'libusb-compat'
    'qt5-base'
    'qt5-multimedia'
    'qt5-serialport'
    'qt5-tools'
    'qt5-websockets'
)

package() {
    cp -a "${srcdir}/usr" "${pkgdir}/"
    if [[ -d "${pkgdir}/usr/local/share/man" ]]; then
        install -d "${pkgdir}/usr/local/man"
        cp -a "${pkgdir}/usr/local/share/man/." "${pkgdir}/usr/local/man/"
        rm -rf "${pkgdir}/usr/local/share/man"
    fi
}
