# Maintainer: xifan <xifan2333@gmail.com>
pkgname=river-git-bin
_pkgname=river
pkgver=0.6.0dev.r1819.g1f036898f232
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
sha256sums_x86_64=('fbcfe411b0341f55923b4f706df0696582abc9383ec8af9db412832252c6f924')

package() {
	cp -a "${srcdir}/binary/usr" "${pkgdir}/"
}
