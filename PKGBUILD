# Maintainer: Izuna <izuna.seikatsu AT ccbluex DOT net>
# Submitter: XSilverTH <XSilverTH AT proton DOT me>

# I keep forgetting the command to generate the .SRCINFO file, so I put it here as a reminder.
# makepkg --printsrcinfo > .SRCINFO

pkgname=liquidlauncher-bin
pkgver=0.8.0
pkgrel=1
pkgdesc="A custom Minecraft launcher for LiquidBounce"
arch=('x86_64' 'aarch64')
url="https://liquidbounce.net"
license=('GPL3')
depends=('cairo' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2' 'gtk4' 'gtk3' 'hicolor-icon-theme' 'libsoup' 'openssl' 'webkit2gtk-4.1')
options=('!strip' '!emptydirs')
install=${pkgname}.install
source_x86_64=("https://github.com/CCBlueX/LiquidLauncher/releases/download/v${pkgver}/liquidlauncher_${pkgver}_amd64.deb")
source_aarch64=("https://github.com/CCBlueX/LiquidLauncher/releases/download/v${pkgver}/liquidlauncher_${pkgver}_arm64.deb")
sha512sums_x86_64=('1b92175e55a5ba8d2d97583677b3d09859c9b811b98fd0d519483d115302efe3b8f5701c3cafdeae1cefe85fcf9ed7eb3c0a0090099bc18c8cbe343ff648bb54')
sha512sums_aarch64=('cfbc8a2ecade68c1445b0ae7a7c924741c1e7447fbcdf47042dff94918567c16b775c86a406fe463afd0a7270ae4f377de6980cf6e2a2ee72989bc249e6dbbb3')

package(){
	# Extract package data
	tar -xz -f data.tar.gz -C "${pkgdir}"

	# pacman owns updates, keep the launcher from running dpkg on itself
	install -dm755 "${pkgdir}/usr/lib/liquidlauncher"
	mv "${pkgdir}/usr/bin/liquidlauncher" "${pkgdir}/usr/lib/liquidlauncher/"
	install -Dm755 /dev/stdin "${pkgdir}/usr/bin/liquidlauncher" <<-'EOF'
	#!/bin/sh
	LIQUIDLAUNCHER_SKIP_UPDATE=1 exec /usr/lib/liquidlauncher/liquidlauncher "$@"
	EOF
}
