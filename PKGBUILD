
# Maintainer: Shreyan Parajuli

pkgname=photo2pdf-bin
pkgver=1.1.0
pkgrel=3
pkgdesc="Convert photos into PDFs and PDFs back into photos"
arch=('x86_64')
url="https://github.com/srynprjl/Photo2PDF"
license=('GPL-3.0-or-later')

depends=('gtk3' 'glib2' 'gcc-libs' 'zlib')

_appname=photo2pdf
_appid=com.sysnefo.photo2pdf
_archive="${_appname}-${pkgver}-linux-x86_64.tar.gz"

source=(
    "${_archive}::${url}/releases/download/v${pkgver}/${_archive}"
)

sha256sums=('SKIP')

options=('!strip' '!debug')

package() {
    local appsrc="${srcdir}/${_appname}-${pkgver}"
    local appdir="${pkgdir}/opt/${_appname}"

    # Application files
    install -dm755 "$appdir"
    cp -a "$appsrc/." "$appdir/"

    # Executable
    install -dm755 "${pkgdir}/usr/bin"
    ln -s "/opt/${_appname}/${_appname}" \
        "${pkgdir}/usr/bin/${_appname}"

    # Desktop entry
    install -Dm644 \
        "${appsrc}/share/applications/${_appid}.desktop" \
        "${pkgdir}/usr/share/applications/${_appid}.desktop"

    # Icons
    install -dm755 "${pkgdir}/usr/share/icons"
    cp -a "${appsrc}/share/icons/hicolor" \
        "${pkgdir}/usr/share/icons/"

    # Desktop launcher
    sed -i \
        -e "s|^Exec=.*|Exec=${_appname} %U|" \
        -e "s|^TryExec=.*|TryExec=${_appname}|" \
        "${pkgdir}/usr/share/applications/${_appid}.desktop"
}
