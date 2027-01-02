# Maintainer: DiM

pkgname=astra-wormhole-bin
_pkgname=astra-wormhole
pkgver=1.2.0
pkgrel=1
pkgdesc='Material 3 Expressive xdg-desktop-portal backend for Hyprland (prebuilt binary)'
arch=('x86_64')
url='https://github.com/AstraSuite/Wormhole'
license=('GPL-3.0-only')
depends=(
	'libgcc'
	'libstdc++'
	'glibc'
	'glib2'
	'kservice'
	'qt6-base'
	'qt6-declarative'
	'qt6-svg'
	'wayland'
	'xdg-desktop-portal'
)
optdepends=(
	'astra-atlas: the file chooser (atlas --pick)'
	'xdg-desktop-portal-hyprland: screen sharing, screenshots and global shortcuts'
	'xdg-desktop-portal-gtk: the portals Wormhole leaves to GTK'
	'kwallet: app secrets, with the KWallet secret portal'
	'gnome-keyring: app secrets, instead of KWallet'
)
provides=('astra-wormhole')
conflicts=('astra-wormhole' 'astra-wormhole-git')
options=('!strip' '!debug')
_raw="https://raw.githubusercontent.com/AstraSuite/Wormhole/v${pkgver}"
source=(
	"${_pkgname}-v${pkgver}::https://github.com/AstraSuite/Wormhole/releases/download/v${pkgver}/${_pkgname}-v${pkgver}"
	"wormhole-${pkgver}.portal::${_raw}/assets/portal/wormhole.portal"
	"wormhole-portals-${pkgver}.conf::${_raw}/assets/portal/portals.conf"
	"wormhole-dbus-${pkgver}.service.in::${_raw}/assets/portal/org.freedesktop.impl.portal.Desktop.wormhole.service.in"
	"wormhole-systemd-${pkgver}.service.in::${_raw}/assets/init/xdg-desktop-portal-wormhole.service.in"
	"LICENSE-${pkgver}::${_raw}/LICENSE"
)
sha256sums=('7ca8e150fa463998f2f6e3ee9ca8568da2a1fd9dd1c03d53dbc649bb34dafc14'
            '641a39ef5c8b27b9bd968b990de9237af6359c530cb770bf57bddd78ab6f57c0'
            '518935b936d6ce9980a8b0d11e295ee30e441d86084ec7ad8c497844d895394d'
            '5bc3059d3f04dd17d18b0aa4fdec15e92b729957f7910e4d7142452cb6dc75de'
            '924543c488bbdcf5a528092c955be7be806ee1c1cf7325116ec593ccfdc96947'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')

package() {
	# The same files the CMake install lays out.
	install -Dm755 "${_pkgname}-v${pkgver}" "${pkgdir}/usr/bin/wormhole"
	ln -s wormhole "${pkgdir}/usr/bin/xdg-desktop-portal-wormhole"
	ln -s wormhole "${pkgdir}/usr/bin/wormhole-share-picker"
	install -Dm644 "wormhole-${pkgver}.portal" "${pkgdir}/usr/share/xdg-desktop-portal/portals/wormhole.portal"
	install -Dm644 "wormhole-portals-${pkgver}.conf" "${pkgdir}/usr/share/xdg-desktop-portal/wormhole-portals.conf"
	sed 's|@WORMHOLE_BIN@|/usr/bin/wormhole|' "wormhole-dbus-${pkgver}.service.in" |
		install -Dm644 /dev/stdin "${pkgdir}/usr/share/dbus-1/services/org.freedesktop.impl.portal.Desktop.wormhole.service"
	sed 's|@WORMHOLE_BIN@|/usr/bin/wormhole|' "wormhole-systemd-${pkgver}.service.in" |
		install -Dm644 /dev/stdin "${pkgdir}/usr/lib/systemd/user/xdg-desktop-portal-wormhole.service"
	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
