# Maintainer: Luís Fonseca <luispfonseca@gmail.com>
_pkgname=en-croissant

pkgname="${_pkgname}"-bin
pkgver=0.16.2
pkgrel=1
pkgdesc="The Ultimate Chess Toolkit"
arch=('x86_64')
url="https://github.com/franciscoBSalgueiro/en-croissant"
license=('GPL-3.0-only')
conflicts=("en-croissant")
options=('!debug')
depends=('hicolor-icon-theme'
	pango
	webkit2gtk-4.1
	gtk3
	libsoup3
	glib2
	cairo
	gcc-libs
	gdk-pixbuf2
	glibc
	dbus
)
optdepends=('xdg-utils: register the encroissant:// link handler')

source_x86_64=("https://github.com/franciscoBSalgueiro/en-croissant/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb")
sha256sums_x86_64=('886c1f3fd31a471e01364631ee004928854aa156d5501058dc5e1c58b425e660')

package() {
	bsdtar -xf data.tar.* -C $pkgdir
	chown -R root:root $pkgdir
}
