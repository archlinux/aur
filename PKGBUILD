# Maintainer: DiM

pkgname=astra-wormhole-git
_pkgname=Wormhole
pkgver=1.2.0.r0.g1c19250
pkgrel=1
pkgdesc='Material 3 Expressive xdg-desktop-portal backend for Hyprland (git version)'
arch=('x86_64' 'aarch64')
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
makedepends=('cmake' 'git' 'qt6-shadertools' 'wayland-protocols')
optdepends=(
	'astra-atlas: the file chooser (atlas --pick)'
	'xdg-desktop-portal-hyprland: screen sharing, screenshots and global shortcuts'
	'xdg-desktop-portal-gtk: the portals Wormhole leaves to GTK'
	'kwallet: app secrets, with the KWallet secret portal'
	'gnome-keyring: app secrets, instead of KWallet'
)
provides=('astra-wormhole')
conflicts=('astra-wormhole' 'astra-wormhole-bin')
source=("${_pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
	cd "${_pkgname}"
	git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
	cmake -B build -S "${_pkgname}" \
		-DCMAKE_BUILD_TYPE=None \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DINIT_SYSTEM=systemd \
		-Wno-dev
	cmake --build build
}

package() {
	DESTDIR="${pkgdir}" cmake --install build
	install -Dm644 "${_pkgname}"/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
