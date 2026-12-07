# Maintainer: Guru <anjanaya@gmail.com>
pkgname=rex-terminal-bin
_pkgname=rex-terminal
pkgver=1.0.0
pkgrel=1
pkgdesc="Lightweight workspace terminal with a GPU-accelerated terminal, code editor, git tools and web preview"
arch=('x86_64')
url="https://github.com/Gazi2050/rex"
license=('Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'glib2' 'cairo' 'gdk-pixbuf2' 'libsoup3' 'dbus' 'hicolor-icon-theme')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.deb::https://github.com/Gazi2050/rex/releases/download/v${pkgver}/Rex_Terminal_${pkgver}_amd64.deb"
        "LICENSE-${pkgver}::https://raw.githubusercontent.com/Gazi2050/rex/v${pkgver}/LICENSE")
noextract=("LICENSE-${pkgver}")
sha256sums=('bc3bc89b08c26f833413768cb0a4dde12f130df1adddf4417f5d51167af897df'
            'cb2d1edc19d5289394d10b53a654e4f708a6f3bfb2e92d12015573dd00106a07')

package() {
    bsdtar -xf "${srcdir}/data.tar.gz" -C "${pkgdir}"

    # Tauri names the desktop file after the product name and puts the 256px icon in a non-standard dir
    mv "${pkgdir}/usr/share/applications/Rex Terminal.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
    mv "${pkgdir}/usr/share/icons/hicolor/256x256@2" "${pkgdir}/usr/share/icons/hicolor/256x256"

    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
