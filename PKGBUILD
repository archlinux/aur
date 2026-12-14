# Maintainer: Omansh Krishn <omansh@duck.com>

pkgname=saturn-canary-bin
pkgver=4.0.4
_canary_rel=77
pkgrel=1
pkgdesc="Cross-platform deezer, SoundCloud, YouTube Music & Neurokaraoke client made in Flutter - Canary Version"
arch=('x86_64')
url="https://github.com/Sheathed/Saturn"
license=('GPL-3.0-only')
makedepends=('patchelf')
depends=(
    'gtk3'
    'webkit2gtk-4.1'
    'libsoup3'
    'glib2'
    'mpv'
    'libx11'
    'libxi'
    'libepoxy'
    'fontconfig'
    'glibc'
    'hicolor-icon-theme'
)
provides=( 'saturnmusic' 'saturn-dev-bin' )
conflicts=('saturn-canary-git')

source=( "${url}/releases/download/v${pkgver}-dev.${_canary_rel}/saturn-dev-${pkgver}+${_canary_rel}-linux-dev.${_canary_rel}.deb" )
#https://github.com/Sheathed/Saturn/v4.0.4-dev.71/saturn-dev-4.0.4+71-linux-dev.71.deb
sha256sums=('dd7254fe39743d9bd5a92686f9a7aa89542674e52fa481f4c85c8f420647b7fb')

package() {
	cd "${srcdir}"
	tar -xf "${srcdir}/data.tar.zst"
	install -dm755 "${pkgdir}/opt"
	cp --preserve=mode -r "${srcdir}/opt/Saturn" "${pkgdir}/opt/saturn-canary"

	for lib in "${pkgdir}"/opt/saturn-canary/lib/*.so; do
		patchelf --set-rpath '$ORIGIN' "$lib"
	done

	install -dm755 "${pkgdir}/usr/bin"
	ln -s "/opt/saturn-canary/Saturn" "${pkgdir}/usr/bin/saturn-canary"

	for res in 128x128 256x256; do
		install -dm755 "${pkgdir}/usr/share/icons/hicolor/${res}/apps"
		install -m644 "${srcdir}/usr/share/icons/hicolor/${res}/apps/Saturn.png" "${pkgdir}/usr/share/icons/hicolor/${res}/apps/s.s.saturn.canary.png"
	done

	install -dm755 "${pkgdir}/usr/share/applications"
	sed -i "s|Exec=.*|Exec=saturn-canary %U|" "${srcdir}/usr/share/applications/Saturn.desktop"
	sed -i "s|Icon=.*|Icon=s.s.saturn.canary|" "${srcdir}/usr/share/applications/Saturn.desktop"
	install -Dm644 "${srcdir}/usr/share/applications/Saturn.desktop" "${pkgdir}/usr/share/applications/s.s.saturn.canary.desktop"

}
