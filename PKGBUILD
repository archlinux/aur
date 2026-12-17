# Maintainer: Izuna <izuna.seikatsu AT ccbluex DOT net>

# NOTE: liquidlauncher-bin is the recommended package. It uses the official .deb
# build, needs no fuse2/AppImage runtime and integrates better with the system.

_pkgname=LiquidLauncher
_binname=liquidlauncher

pkgname="liquidlauncher-appimage"
pkgver=0.8.0
pkgrel=1
pkgdesc="A custom Minecraft launcher for LiquidBounce"
arch=('x86_64' 'aarch64')
url="https://github.com/CCBlueX/LiquidLauncher"
license=('GPL3')
depends=('zlib' 'fuse2')
options=(!strip)
install="${pkgname}.install"
_appimage="${_pkgname}-${pkgver}-${CARCH}.AppImage"
noextract=("${_pkgname}-${pkgver}-x86_64.AppImage" "${_pkgname}-${pkgver}-aarch64.AppImage")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.AppImage::https://github.com/CCBlueX/LiquidLauncher/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.AppImage")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.AppImage::https://github.com/CCBlueX/LiquidLauncher/releases/download/v${pkgver}/${_pkgname}_${pkgver}_aarch64.AppImage")
sha512sums_x86_64=('9026eee22b815ec65b715dfee6d7538dcb09a70f834877dfcaf62138e2b564a85d326de2c8573337499ba8cc90a5ddcdaf190c897937a59de358429b7c487523')
sha512sums_aarch64=('2365aa988250d011f61e2674f380e4de63495c843d11dc0d68e2c20dd294daa22da6fd18e7ec79f2162719682c0f5a826073882463896387348db0d908f15cbd')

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

    # Wrapper executable; pacman owns updates, the AppImage in /opt is not ours to replace
    install -Dm755 /dev/stdin "${pkgdir}/usr/bin/${_binname}" <<EOF
#!/bin/sh
LIQUIDLAUNCHER_SKIP_UPDATE=1 exec /opt/${pkgname}/${pkgname}.AppImage "\$@"
EOF
}

