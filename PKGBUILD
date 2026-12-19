# Maintainer: xifan <xifan2333@gmail.com>
pkgname=vremote-bin
_pkgname=vremote
pkgver=0.2.1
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
sha256sums_x86_64=('0336cbd0297f8778a19313b65018cc1d7fb8c0c25714ef1f93990da4eb5d67de')

package() {
	# Leave the upstream makepkg metadata behind.
	cp -a "${srcdir}/usr" "${pkgdir}/"
}
