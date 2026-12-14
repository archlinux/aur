# Maintainer: Omansh Krishn <omansh@duck.com>

_pkgname=saturn-dev
pkgname=${_pkgname}-bin
pkgver=4.0.4
_dev_rel=77
pkgrel=1
pkgdesc="Cross-platform deezer, SoundCloud, YouTube Music & Neurokaraoke client made in Flutter - Dev Version"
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
provides=( 'saturnmusic' )
conflicts=('saturn-dev-git')

source=( "${url}/releases/download/v${pkgver}-dev.${_dev_rel}/saturn-dev-${pkgver}+${_dev_rel}-linux-dev.${_dev_rel}.deb" )

sha256sums=('dd7254fe39743d9bd5a92686f9a7aa89542674e52fa481f4c85c8f420647b7fb')

package() {
	cd "${srcdir}"
	tar -xf "${srcdir}/data.tar.zst"
	install -dm755 "${pkgdir}/opt"
	cp --preserve=mode -r "${srcdir}/opt/Saturn" "${pkgdir}/opt/${_pkgname}"

	for lib in "${pkgdir}"/opt/${_pkgname}/lib/*.so; do
		patchelf --set-rpath '$ORIGIN' "$lib"
	done

	install -dm755 "${pkgdir}/usr/bin"
	ln -s "/opt/${_pkgname}/Saturn" "${pkgdir}/usr/bin/${_pkgname}"

	for res in 128x128 256x256; do
		install -dm755 "${pkgdir}/usr/share/icons/hicolor/${res}/apps"
		install -m644 "${srcdir}/usr/share/icons/hicolor/${res}/apps/Saturn.png" "${pkgdir}/usr/share/icons/hicolor/${res}/apps/s.s.${_pkgname/-/.}.png"
	done

	install -dm755 "${pkgdir}/usr/share/applications"
	sed -i "s|Exec=.*|Exec=${_pkgname} %U|" "${srcdir}/usr/share/applications/Saturn.desktop"
	sed -i "s|Icon=.*|Icon=s.s.${_pkgname/-/.}|" "${srcdir}/usr/share/applications/Saturn.desktop"
	install -Dm644 "${srcdir}/usr/share/applications/Saturn.desktop" "${pkgdir}/usr/share/applications/s.s.${_pkgname/-/.}.desktop"
}
