# Maintainer: xifan <xifan2333@gmail.com>
pkgname=vremote-bin
_pkgname=vremote
pkgver=0.2.0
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
sha256sums_x86_64=('37c9b16fdcebcb9cee915fc0ceaaa74faea38881d7ca98611464dd7e73828101')

package() {
	# Leave the upstream makepkg metadata behind.
	cp -a "${srcdir}/usr" "${pkgdir}/"
}
