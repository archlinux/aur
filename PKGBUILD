# Maintainer: xifan <xifan2333@gmail.com>
pkgname=vremote-bin
_pkgname=vremote
pkgver=0.1.0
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
sha256sums_x86_64=('9df4521217fdf3d46f3ce63319d29723eab382e649c1fe2396da8dc65669a8e7')

package() {
	# Leave the upstream makepkg metadata behind.
	cp -a "${srcdir}/usr" "${pkgdir}/"
}
