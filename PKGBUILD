# Maintainer: xifan <xifan2333@gmail.com>
pkgname=river-git-bin
_pkgname=river
pkgver=0.6.0dev.r1823.ge133fed0f340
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
sha256sums_x86_64=('ae80201a19fd1970b8c4df0ef982f488003e8173be5811c70d980c2debd4c1b6')

package() {
	cp -a "${srcdir}/binary/usr" "${pkgdir}/"
}
