pkgname=wsjtz-bin
pkgver=2.0.23
pkgrel=3
pkgdesc="Precompiled WSJT-Z (fork of WSJT-X with automation features)"
arch=('x86_64')
url="https://github.com/sq9fve/wsjt-z"
license=('GPL3')
provides=('wsjtz' 'wsjtx')
conflicts=('wsjtz' 'wsjtx')
source_x86_64=("https://github.com/simona70/wsjtz-bin-releases/releases/download/v2.0.23-2/wsjtz-bin-2.0.23-2-x86_64.tar.zst")
sha256sums_x86_64=('89eaa1b90e3252b7bf3d75f86f4f0d18a210ebb772820520c02ac15a61a3661d')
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
}
