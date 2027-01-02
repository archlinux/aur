# Maintainer: DiM

pkgname=astra-wormhole
pkgver=1.1.0
pkgrel=1
pkgdesc='Material 3 Expressive xdg-desktop-portal backend for Hyprland'
arch=('x86_64' 'aarch64')
url='https://github.com/AstraSuite/Wormhole'
license=('GPL-3.0-only')
depends=(
	'libgcc'
	'libstdc++'
	'glibc'
	'glib2'
	'qt6-base'
	'qt6-declarative'
	'qt6-svg'
	'xdg-desktop-portal'
)
makedepends=('cmake' 'qt6-shadertools')
optdepends=(
	'astra-atlas: the file chooser (atlas --pick)'
	'xdg-desktop-portal-hyprland: screen sharing, screenshots and global shortcuts'
	'xdg-desktop-portal-gtk: the portals Wormhole leaves to GTK'
	'kwallet: app secrets, with the KWallet secret portal'
	'gnome-keyring: app secrets, instead of KWallet'
)
conflicts=('astra-wormhole-bin' 'astra-wormhole-git')
source=("https://github.com/AstraSuite/Wormhole/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('b1707fee083ccc9a9b4400b3e65decd5ada869e85be6e697c9cfbb691fdebc74')

build() {
	# The release tarball has no git history to read the version from
	cmake -B build -S "${pkgname}-${pkgver}" \
		-DCMAKE_BUILD_TYPE=None \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DWORMHOLE_VERSION="${pkgver}" \
		-DINIT_SYSTEM=systemd \
		-Wno-dev
	cmake --build build
}

package() {
	DESTDIR="${pkgdir}" cmake --install build
	install -Dm644 "${pkgname}-${pkgver}"/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
