# Maintainer: czyt <czytcn@gmail.com>

pkgname=ming-bin
pkgver=0.1.33
pkgrel=1
pkgdesc="MingHub desktop client for the EasyTier control plane"
arch=('x86_64')
url="https://ca-x.github.io/minghub-web/"
license=('GPL-3.0-only')
depends=('cairo' 'dbus' 'fontconfig' 'gcc-libs' 'glib2' 'glibc' 'graphene' 'gtk4' 'harfbuzz' 'hicolor-icon-theme' 'pango')
optdepends=('xdg-desktop-portal: desktop portal integration')
provides=('ming')
conflicts=('ming' 'ming-git')
options=('!strip' '!debug')

_archive="ming-linux-x86_64.tar.gz"
source_x86_64=("${pkgname}-${pkgver}-linux-x86_64.tar.gz::https://github.com/ca-x/minghub-web/releases/download/ming-v${pkgver}/${_archive}")
sha256sums_x86_64=('91012fbc1d29b17ae4d50d46e6d4c7fce28d7c1cdbbf58a0d631836cd0b430e4')

package() {
    # The NSH runtime resolves nsh/ next to the canonical executable path, so
    # keep the whole bundle in one directory and link to its launcher.
    install -dm755 "${pkgdir}/usr/lib/ming"
    cp -a "${srcdir}/ming/." "${pkgdir}/usr/lib/ming/"

    install -dm755 "${pkgdir}/usr/bin"
    ln -s ../lib/ming/ming "${pkgdir}/usr/bin/ming"

    install -Dm644 "${pkgdir}/usr/lib/ming/app.minghub.ming.desktop" \
        "${pkgdir}/usr/share/applications/app.minghub.ming.desktop"
    sed -i 's|^Exec=ming |Exec=/usr/bin/ming |' \
        "${pkgdir}/usr/share/applications/app.minghub.ming.desktop"
    rm -f "${pkgdir}/usr/lib/ming/app.minghub.ming.desktop"

    install -Dm644 "${pkgdir}/usr/lib/ming/app.minghub.ming.png" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/app.minghub.ming.png"

    install -Dm644 "${pkgdir}/usr/lib/ming/app.minghub.ming.metainfo.xml" \
        "${pkgdir}/usr/share/metainfo/app.minghub.ming.metainfo.xml"
    rm -f "${pkgdir}/usr/lib/ming/app.minghub.ming.metainfo.xml"

}
