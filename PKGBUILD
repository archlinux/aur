# Maintainer: czyt <czytcn@gmail.com>

pkgname=nex-bin
pkgver=0.1.2
pkgrel=1
pkgdesc="Terminal emulator with persistent sessions, tabs, and splits"
arch=('x86_64')
url="https://github.com/huacnlee/nex"
license=('LicenseRef-Unlicensed')
depends=('cairo' 'fontconfig' 'gcc-libs' 'glib2' 'glibc' 'graphene' 'gtk4' 'harfbuzz' 'hicolor-icon-theme' 'pango')
optdepends=('xdg-desktop-portal: desktop portal integration')
conflicts=('nex' 'nex-git')
options=('!strip' '!debug')

_archive="nex-linux-x86_64.tar.gz"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/huacnlee/nex/releases/download/v${pkgver}/${_archive}")
sha256sums_x86_64=('071dd9ec627592a15e6a580e5f3e276001c5db5df3164bca37ad5ac1b8568923')

package() {
    # The NSH runtime resolves its nsh/ bundle relative to the canonical
    # executable path, so keep the whole app directory together.
    install -dm755 "${pkgdir}/usr/lib/nex"
    cp -a "${srcdir}/Nex/." "${pkgdir}/usr/lib/nex/"

    install -dm755 "${pkgdir}/usr/bin"
    ln -s ../lib/nex/Nex "${pkgdir}/usr/bin/nex"

    install -Dm644 "${pkgdir}/usr/lib/nex/com.huacnlee.nex.desktop" \
        "${pkgdir}/usr/share/applications/com.huacnlee.nex.desktop"
    sed -i 's|^Exec=Nex$|Exec=/usr/bin/nex|' \
        "${pkgdir}/usr/share/applications/com.huacnlee.nex.desktop"
    rm -f "${pkgdir}/usr/lib/nex/com.huacnlee.nex.desktop"

    install -Dm644 "${pkgdir}/usr/lib/nex/com.huacnlee.nex.png" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/com.huacnlee.nex.png"

    install -Dm644 "${pkgdir}/usr/lib/nex/com.huacnlee.nex.metainfo.xml" \
        "${pkgdir}/usr/share/metainfo/com.huacnlee.nex.metainfo.xml"
    rm -f "${pkgdir}/usr/lib/nex/com.huacnlee.nex.metainfo.xml"

    # Upstream publishes no license file or license declaration for v0.1.2.
    install -Dm644 /dev/stdin "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE" <<'LICENSE_EOF'
Nex has no license file or license declaration in its upstream repository as
of v0.1.2. No license terms are published by the upstream project.
LICENSE_EOF
}
