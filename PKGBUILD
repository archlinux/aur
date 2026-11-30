# Maintainer: munsternet <munsternet at ik dot me>

_pkgname=vatis
pkgname="${_pkgname}-appimage"
pkgver=4.1.0_beta.23
pkgrel=1
pkgdesc="The latest stable AppImage of vATIS - an ATIS Solution for VATSIM"
arch=('x86_64')
url="https://vatis.app"
license=('GPL-3.0-or-later')
provides=("${pkgname}")
# only needs fuse; rest is dlopen'ed by the runtime
depends=('fuse3' 'hicolor-icon-theme' 'fontconfig' 'ttf-font' 'icu' 'openssl' 'alsa-lib'
         'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libsm' 'libice')
optdepends=('libpulse: PulseAudio/PipeWire audio output')
options=(!strip !debug)

_appimage="${pkgname}-${pkgver}.AppImage"
_desktop_prefix="org.vatsim.${_pkgname}"

source=("${_appimage}::https://hub.vatis.app/download/linux")
noextract=("${_appimage}")
b2sums=('12414bd4f864b23e578470c8c371ce97f3bc833a51a25b31e30d9fa8182baaf40b4733aabfaf91ecd8d192a51013cbacfec1635ba77328e6c00555d8124598fa')

prepare() {
	chmod +x "${_appimage}"
  ./"${_appimage}" --appimage-extract
}

build() {
	# Adjust .desktop so it will work outside of AppImage container
	sed -i -E "s|^Exec=.*|Exec=env DESKTOPINTEGRATION=false /usr/bin/${_pkgname}|"\
		"squashfs-root/${_desktop_prefix}.desktop"
	# Fix permissions; .AppImage permissions are 700 for all directories
	chmod -R a-x+rX squashfs-root/usr
}

package() {
    # AppImage
    install -Dm755 "${srcdir}/${_appimage}" "${pkgdir}/opt/${pkgname}/${pkgname}.AppImage"

    # Desktop file
    install -Dm644 "${srcdir}/squashfs-root/${_desktop_prefix}.desktop"\
            "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

    # Icon images
    install -Dm644 "${srcdir}/squashfs-root/${_desktop_prefix}.png"\
            "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${_desktop_prefix}.png"

    # Symlink executable
    install -dm755 "${pkgdir}/usr/bin"
    ln -s "/opt/${pkgname}/${pkgname}.AppImage" "${pkgdir}/usr/bin/${_pkgname}"
}
