# Maintainer: Matteo Bonora <bonora.matteo@gmail.com>

pkgname=eez-studio-appimage
pkgver=0.30.1
pkgrel=1
pkgdesc="Cross-platform low-code GUI and automation"
arch=('x86_64' 'aarch64')
url="https://github.com/eez-open/studio/releases"
license=('GPL')
options=(!strip)

depends=(
    'nss'
    'atkmm'
    'cups'
    'gtk3'
    'alsa-lib'
    'python'
)

source=(
    "${pkgname}-${pkgver}.AppImage::https://github.com/eez-open/studio/releases/download/v${pkgver}/EEZ-Studio-${pkgver}.AppImage"
)

sha512sums=('1316fa26d1a7cd8061357c328248c906a23f810cf30f9a58cea0c4af26920eb498c68fd15d1fa8d537ea415e6e48e586fb92448a382c341e63c04edccc361e18')

prepare() {
    chmod +x "${srcdir}/${pkgname}-${pkgver}.AppImage"
    cd "${srcdir}"
    rm -rf squashfs-root
    ./"${pkgname}-${pkgver}.AppImage" --appimage-extract
}

build() {
    sed -i "s|Exec=AppRun|Exec=${pkgname%-appimage}|" "${srcdir}/squashfs-root/eezstudio.desktop"
}

package() {
    # Create the application directory
    mkdir -p "${pkgdir}/opt/${pkgname}"

    # Copy extracted AppImage contents to /opt/${pkgname}
    # The trailing dot in the source path ensures hidden files are copied
    cp -a "${srcdir}/squashfs-root/." "${pkgdir}/opt/${pkgname}/"

    # Ensure all files in /opt/${pkgname} have correct permissions
    chmod -R 755 "${pkgdir}/opt/${pkgname}"

    # Install desktop file
    install -Dm644 "${srcdir}/squashfs-root/eezstudio.desktop" "${pkgdir}/usr/share/applications/${pkgname%-appimage}.desktop"

    # Install icon
    install -Dm644 "${srcdir}/squashfs-root/eezstudio.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/eezstudio.png"

    # Create symlink for executable
    mkdir -p "${pkgdir}/usr/bin"
    install -Dm755 "/dev/stdin" "${pkgdir}/usr/bin/${pkgname%-appimage}" <<EOF
#!/bin/bash
export PYTHONPATH=/opt/${pkgname}
exec "/opt/${pkgname}/eezstudio" "\$@"
EOF
}
