# Maintainer: Toadtoad <kingdomkeepersguy@gmail.com>
# based on template: https://wiki.archlinux.org/title/User:SergeyK/AppImage_package_guidelines

_pkgname=kala-paint

pkgname="${_pkgname}"-appimage
pkgver=0.1.36
pkgrel=1
pkgdesc="Painting program built by painters for painters"
arch=('x86_64')
license=('custom:kala-paint')
url="https://kalapaint.app"
depends=('zlib' 'fuse2')
options=(!strip)
_appimage="KalaPaint-${pkgver}-x86_64.AppImage"
source_x86_64=("https://cooldogstudios.com/kalapaint/downloads/${_appimage}")
noextract=("${_appimage}")
sha256sums_x86_64=('a822ea48db94750b201c7e2103ccb055b44add7ad09e7e71dd9cb5b8dc76b863')

prepare() {
    chmod +x "${_appimage}"
    ./"${_appimage}" --appimage-extract
}

build() {
    # Adjust .desktop so it will work outside of AppImage container
    sed -i -E "s|Exec=AppRun|Exec=env DESKTOPINTEGRATION=false /usr/bin/${_pkgname}|"\
        "squashfs-root/${_pkgname}.desktop"
    # Fix permissions; .AppImage permissions are 700 for all directories
    chmod -R a-x+rX squashfs-root/usr
}

package() {
    # AppImage
    install -Dm755 "${srcdir}/${_appimage}" "${pkgdir}/opt/${pkgname}/${pkgname}.AppImage"

    # Desktop file
    install -Dm644 "${srcdir}/squashfs-root/${_pkgname}.desktop"\
            "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

    # Icon images
    install -dm755 "${pkgdir}/usr/share/"
    cp -a "${srcdir}/squashfs-root/usr/share/icons" "${pkgdir}/usr/share/"

    # Symlink executable
    install -dm755 "${pkgdir}/usr/bin"
    ln -s "/opt/${pkgname}/${pkgname}.AppImage" "${pkgdir}/usr/bin/${_pkgname}"

    # License
    install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
    echo "© 2026 Cooldog Studios Ltd" > "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
