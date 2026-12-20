# Maintainer: xifan <xifan2333@gmail.com>
pkgname=vremote-bin
_pkgname=vremote
pkgver=0.2.2
pkgrel=1
pkgdesc="Linux voice remote daemon, PipeWire virtual microphone, CLI and GUI"
arch=('x86_64')
url="https://github.com/vinput-universe/vremote"
license=('GPL-3.0-or-later')
depends=('bluez' 'dbus' 'pipewire' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'libxcb' 'fontconfig')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=(!strip)
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('08f70ea5b093bf57112454dd0c934d46f9ab2630af076e0e2a7a31e5c042a6aa')

package() {
	# Leave the upstream makepkg metadata behind.
	cp -a "${srcdir}/usr" "${pkgdir}/"
}
