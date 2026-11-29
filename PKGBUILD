# Maintainer: Glucy2 <glucy-2@outlook.com>

_pkgname=lapower
pkgname=${_pkgname}-bin
pkgver="0.3.0"
pkgrel="1"
pkgdesc="Desktop companion for WITRN USB power meters and POWER-Z KM003C/KM002C (upstream release deb)"
# Upstream ships a Linux release for x64 only.
arch=('x86_64')
url="https://github.com/KHWLGH/laPower"
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'gtk3' 'libsoup3'
         'systemd-libs' 'webkit2gtk-4.1' 'hicolor-icon-theme')
optdepends=('noto-fonts-cjk: CJK text in the video report export'
            'ttf-dejavu: Latin text in the video report export')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
# Keep the binary byte-identical to the release.
options=('!strip' '!debug')

_deb="${_pkgname}-${pkgver}-linux-x64.deb"
# makepkg does not unpack a .deb itself; package() reads its data.tar.gz.
noextract=("${_deb}")
# The deb has no license or README, so take them from the tag.
source=("${_deb}::${url}/releases/download/v${pkgver}/laPower_${pkgver}_linux-x64.deb"
        "${_pkgname}-${pkgver}-COPYRIGHT::https://raw.githubusercontent.com/KHWLGH/laPower/v${pkgver}/COPYRIGHT"
        "${_pkgname}-${pkgver}-README.md::https://raw.githubusercontent.com/KHWLGH/laPower/v${pkgver}/README.md")
sha256sums=('60ff7c9fbbe21ec8bbd9afd38ced56d7edbc5b9eb737fbef585b3cea7a18c853'
            '5a799621774bb4766eeb9e1f16c320faa9981774cc25c4e362a8aa628a981a56'
            'a9e4535a093ce0e13c00f9c393d8a4f6ea2139ae98964de1dfda582995569c53')

prepare() {
    mkdir -p "${srcdir}/deb"
    bsdtar -xOf "${srcdir}/${_deb}" data.tar.gz | bsdtar -xf - -C "${srcdir}/deb"
}

package() {
    cd "${srcdir}/deb"
    install -Dm0755 usr/bin/lapower "${pkgdir}/usr/bin/lapower"

    # The deb names its 256px icon "256x256@2"; it is a plain 256x256 image.
    install -Dm0644 usr/share/icons/hicolor/32x32/apps/lapower.png \
        "${pkgdir}/usr/share/icons/hicolor/32x32/apps/lapower.png"
    install -Dm0644 usr/share/icons/hicolor/128x128/apps/lapower.png \
        "${pkgdir}/usr/share/icons/hicolor/128x128/apps/lapower.png"
    install -Dm0644 usr/share/icons/hicolor/256x256@2/apps/lapower.png \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/lapower.png"
    # The deb's desktop file has an empty Categories.
    install -Dm0644 /dev/stdin "${pkgdir}/usr/share/applications/lapower.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=laPower
Comment=Desktop companion for WITRN USB power meters and POWER-Z KM003C/KM002C
Exec=lapower
Icon=lapower
Terminal=false
Categories=Utility;
StartupWMClass=lapower
EOF

    # Upstream asks for these rules ("udev rules (required)" in docs/en/DEVELOPMENT.md) but its
    # Linux packages do not install them. uaccess grants the active local session access.
    install -Dm0644 /dev/stdin "${pkgdir}/usr/lib/udev/rules.d/70-lapower.rules" <<'EOF'
SUBSYSTEM=="hidraw", ATTRS{idVendor}=="0716", TAG+="uaccess"
SUBSYSTEM=="usb", ATTR{idVendor}=="5fc9", ATTR{idProduct}=="0063", TAG+="uaccess"
SUBSYSTEM=="usb", ATTR{idVendor}=="5fc9", ATTR{idProduct}=="0061", TAG+="uaccess"
SUBSYSTEM=="tty", ATTRS{idVendor}=="5fc9", TAG+="uaccess"
EOF

    install -Dm0644 "${srcdir}/${_pkgname}-${pkgver}-README.md" "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
    # GPL-3.0 and LGPL-3.0 are in /usr/share/licenses/common; COPYRIGHT says which part is under which.
    # Third-party notices are shown in the app's About page (embedded in the binary).
    install -Dm0644 "${srcdir}/${_pkgname}-${pkgver}-COPYRIGHT" "${pkgdir}/usr/share/licenses/${pkgname}/COPYRIGHT"
}
