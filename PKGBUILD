# Maintainer: aarto <aarto@aur.archlinux.org>
_pkgname="qunleashed"
pkgname=${_pkgname}-bin
pkgver=0.18.2
pkgrel=1
pkgdesc="Companion app for Flipper Zero on Unleashed firmware"
arch=('x86_64')
url="https://q.unleashedflip.com/"
license=('GPL-3.0-or-later')
depends=(
  'glibc>=2.35'
  'libgcc'
  'libstdc++'
  'glib2>=2.72'
  'gtk3'
  'curl'
  'zlib'
  'libepoxy'
  'fontconfig'
  'libusb'
  'systemd-libs'
  'bluez'
  'xdg-desktop-portal'
)
options=('!strip')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
_filename="qunleashed_${pkgver}_linux_x64"
source=("https://github.com/DarkFlippers/qUnleashed/releases/download/${pkgver}/${_filename}")
sha256sums=('6d246f885d657d55fed12b8dfb1e899c6ba40e0ab42905ff1e60149f5df58164')

prepare() {
	local _payload_line
	_payload_line="$(awk '/^__QUNLEASHED_PAYLOAD_BELOW__$/ { print NR + 1; exit }' "${_filename}")"
	tail -n +"${_payload_line}" "${_filename}" | tar -xz -C "${srcdir}"
}

package() {
	cd "${srcdir}"
	mkdir -p "${pkgdir}/opt/qunleashed/lib" "${pkgdir}/usr/bin"
	install -m 755 qunleashed "${pkgdir}/opt/qunleashed/qunleashed"
	install -m 755 lib/crashpad_handler "${pkgdir}/opt/qunleashed/lib/crashpad_handler"
	install -m 644 lib/*.so "${pkgdir}/opt/qunleashed/lib/"
	cp -a data "${pkgdir}/opt/qunleashed/"
	ln -s /opt/qunleashed/qunleashed "${pkgdir}/usr/bin/qunleashed"
}
