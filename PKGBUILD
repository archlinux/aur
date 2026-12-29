# Maintainer: xifan <xifan2333@gmail.com>
pkgname=river-git-bin
_pkgname=river
pkgver=0.6.0dev.r1828.g27a353de68d0
pkgrel=1
pkgdesc='Non-monolithic Wayland compositor with ext-workspace support (unofficial River development binary)'
arch=('x86_64')
url='https://codeberg.org/river/river'
license=('GPL-3.0-only' 'MIT' 'CC-BY-SA-4.0' '0BSD')
depends=('glibc' 'libevdev' 'libinput' 'libxkbcommon' 'pixman' 'wayland' 'wlroots0.20' 'xorg-xwayland')
provides=("${_pkgname}=${pkgver}" 'wayland-compositor')
conflicts=("${_pkgname}" "${_pkgname}-git" "${_pkgname}-classic")
options=(!strip !debug)
_release="https://github.com/xifan2333/river-builds/releases/download/v${pkgver}"
# Matching source, Zig dependencies and build script: ${_release}/river-${pkgver}-source.tar.zst
source_x86_64=("${_release}/river-${pkgver}-x86_64.tar.zst")
sha256sums_x86_64=('e20687e86a706416a1a7622df79b58c3de1683397c344da62563121f6daf6daf')

package() {
	cp -a "${srcdir}/binary/usr" "${pkgdir}/"
}
