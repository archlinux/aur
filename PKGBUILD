# Maintainer: MotherSphere <mothersphere.colony@gmail.com>
pkgname=colony-bin
_pkgname=colony
pkgver=0.12.0
pkgrel=1
pkgdesc="Application launcher for the Project-Colony ecosystem (prebuilt binary)"
arch=('x86_64')
url="https://github.com/Project-Colony/Colony"
license=('GPL-3.0-or-later')
depends=(
    'gcc-libs'
    'openssl'
    'xz'
    'gtk3'
    'xdotool'
    'dbus'
    'vulkan-icd-loader'
)
provides=('colony')
conflicts=('colony' 'colony-git')
source=("${_pkgname}-${pkgver}::${url}/releases/download/v${pkgver}/colony-linux"
        "${_pkgname}-icon-${pkgver}.png::https://raw.githubusercontent.com/Project-Colony/Colony/v${pkgver}/assets/icons/icon.png")
noextract=("${_pkgname}-${pkgver}")
# Split sums so the release automation can update the binary's hash with a
# simple line-anchored sed without touching the (stable) icon hash.
_binsha='a015e91a4bc53fe82397cb8a571015b2ac52e74d64758f2ee28a800901548549'
_iconsha='49b7f62bf243974c5af3072a8b8762d2b5c8c5b20825ed5a30ac265634355268'
sha256sums=("${_binsha}" "${_iconsha}")

package() {
    install -Dm755 "${srcdir}/${_pkgname}-${pkgver}" "${pkgdir}/usr/bin/${_pkgname}"

    # The hicolor icon the desktop entry has referenced all along.
    install -Dm644 "${srcdir}/${_pkgname}-icon-${pkgver}.png" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png"

    # Desktop entry so GNOME/KDE/rofi/wofi launchers pick up Colony.
    install -dm755 "${pkgdir}/usr/share/applications"
    cat > "${pkgdir}/usr/share/applications/colony.desktop" <<'EOF'
[Desktop Entry]
Name=Colony
GenericName=Application Launcher
Comment=Application launcher for the Project-Colony ecosystem
Exec=colony
Icon=colony
Terminal=false
Type=Application
Categories=Utility;System;
Keywords=launcher;apps;project-colony;
StartupNotify=true
EOF
}
