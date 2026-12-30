# Maintainer: Glucy2 <glucy-2@outlook.com>

_pkgname=lapower
pkgname=${_pkgname}-bin
pkgver="0.4.1"
pkgrel="1"
pkgdesc="Desktop companion for WITRN USB power meters and POWER-Z KM003C/KM002C (upstream release deb)"
# Upstream ships a Linux release for x64 only.
arch=('x86_64')
url="https://github.com/KHWLGH/laPower"
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'systemd-libs' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
         'vulkan-icd-loader' 'hicolor-icon-theme')
optdepends=('vulkan-driver: GPU rendering via Vulkan'
            'wayland: Wayland session'
            'xdg-desktop-portal: native file dialogs'
            'noto-fonts-cjk: CJK text in the UI and video report export'
            'ttf-dejavu: Latin text in the UI and video report export')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
# Keep the binary byte-identical to the release.
options=('!strip' '!debug')

_deb="${_pkgname}-${pkgver}-linux-x64.deb"
# makepkg does not unpack a .deb itself; prepare() reads its data.tar.* archive.
noextract=("${_deb}")
# The deb ships COPYRIGHT/LICENSE but not README.md, so take README.md from the tag.
source=("${_deb}::${url}/releases/download/v${pkgver}/laPower_${pkgver}_linux-x64.deb"
        "${_pkgname}-${pkgver}-README.md::https://raw.githubusercontent.com/KHWLGH/laPower/v${pkgver}/README.md")
sha256sums=('fdbe6f85d99170a470a9f8b4486ff874b0af4fc6a3983a3cf053f92ef1a96f64'
            '3d640ed935ffdbd29e5e67630174b0abf3e1a41a04f2f2333ea20fb59d461185')

prepare() {
    mkdir -p "${srcdir}/deb"
    local data_tar
    data_tar=$(bsdtar -tf "${srcdir}/${_deb}" | grep -E '^(\./)?data\.tar\.' | head -n1)
    bsdtar -xOf "${srcdir}/${_deb}" "${data_tar}" | bsdtar -xf - -C "${srcdir}/deb"
}

package() {
    cd "${srcdir}/deb"
    install -Dm0755 usr/bin/lapower "${pkgdir}/usr/bin/lapower"

    install -Dm0644 usr/share/icons/hicolor/512x512/apps/io.github.khwlgh.lapower.png \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/io.github.khwlgh.lapower.png"
    install -Dm0644 usr/share/applications/io.github.khwlgh.lapower.desktop \
        "${pkgdir}/usr/share/applications/io.github.khwlgh.lapower.desktop"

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
    install -Dm0644 usr/share/doc/lapower/COPYRIGHT "${pkgdir}/usr/share/licenses/${pkgname}/COPYRIGHT"
}
