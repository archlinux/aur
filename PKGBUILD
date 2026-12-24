# Maintainer: taotieren <admin@taotieren.com>

pkgname=probex-insight-bin
_tagname=0.3.5
pkgver=${_tagname//-/_}
pkgrel=1
pkgdesc="Embedded ELF Debugger Workbench (HPMicro RISC-V)"
arch=(x86_64)
url="https://github.com/probex-embedded/probex-insight"
license=('BSD-3-Clause')
provides=(${pkgname%-bin})
conflicts=(${pkgname%-bin})
depends=(
    dbus
    gdk-pixbuf2
    gstreamer
    gtk3
    hicolor-icon-theme
    libsoup3
    systemd-libs
    webkit2gtk-4.1
)
makedepends=(
    libarchive
)
optdepends=(
    "probex-host-tools: Rust host tools for ProbeX USB probes - Desktop, CLI, GDB server, MCP server and shared debug runtime"
)
backup=()
options=(!debug !strip)
install=
_pkgname=ProbeX.Insight
source=("${_pkgname}_${pkgver}_amd64.deb::${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb"
        "${pkgname}-LICENSE::https://raw.githubusercontent.com/probex-embedded/probex-insight/v${pkgver}/LICENSE")
sha256sums=('3b7f156458a50c0ced6454e046ceafecdfe451c36c3f1a96251f0211dd19306c'
            'c683824eec980705bf952b9771ae0966846fc439d8fcb69636ce8708ac023747')
noextract=("${_pkgname}_${pkgver}_amd64.deb")

package() {
    bsdtar -xf "${srcdir}/${_pkgname}_${pkgver}_amd64.deb" -C "${srcdir}"
    bsdtar -xf "${srcdir}/data.tar.gz" -C "${pkgdir}"

    _optroot="${pkgdir}/opt/probex-embedded/${pkgname%-bin}"
    install -dm0755 "${_optroot}/bin" "${_optroot}/lib"
    mv "${pkgdir}/usr/bin/probex-insight" "${_optroot}/bin/probex-insight"
    mv "${pkgdir}/usr/lib/ProbeX Insight" "${_optroot}/lib/ProbeX Insight"
    rmdir "${pkgdir}/usr/bin" "${pkgdir}/usr/lib"

    install -dm0755 "${pkgdir}/usr/bin"
    ln -s "/opt/probex-embedded/${pkgname%-bin}/bin/probex-insight" "${pkgdir}/usr/bin/probex-insight"

    sed -i 's|GROUP="plugdev"|GROUP="uucp"|g' \
        "${_optroot}/lib/ProbeX Insight/resources/99-probex-usb.rules"
    install -Dm0644 "${_optroot}/lib/ProbeX Insight/resources/99-probex-usb.rules" \
        "${pkgdir}/usr/lib/udev/rules.d/99-probex-usb.rules"

    install -Dm0644 "${srcdir}/${pkgname}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
