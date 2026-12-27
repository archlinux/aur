pkgname=wsjtz-bin
pkgver=2.0.23
pkgrel=5
pkgdesc="Precompiled WSJT-Z (fork of WSJT-X with automation features)"
arch=('x86_64')
url="https://github.com/sq9fve/wsjt-z"
license=('GPL3')
provides=('wsjtz' 'wsjtx')
conflicts=('wsjtz' 'wsjtx')
source_x86_64=("https://github.com/simona70/wsjtz-bin-releases/releases/download/v2.0.23-5/wsjtz-bin-2.0.23-5-x86_64.tar.zst")
sha256sums_x86_64=('d08a363f1e54f17c0d6f9cdfc66a6683c3b1bcde28a7c3bb3f0075409c43aaa6')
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
