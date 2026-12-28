# Maintainer: Gary S Martin (K6AE) <gsm--3782cielo+chirp[at]martin-fam[dot]net>

pkgname=chirp-next-bin
pkgver=20261225
pkgrel=2
epoch=1
pkgdesc="GUI tool for programming ham radios (AppImage binary)"
arch=('x86_64')
url="https://chirpmyradio.com/projects/chirp/wiki/Home"
license=('GPL-3.0-or-later')

optdepends=('hamradio-menus: XDG menus for ham radio software')

provides=('chirp')
conflicts=('chirp' 'chirp-daily' 'chirp-next')

options=('!strip' '!debug')

_appimage="Chirp-${pkgver}-${CARCH}.AppImage"

noextract=("${_appimage}")

source=(
    "${_appimage}::https://github.com/GaryScottMartin/chirp-next-mirror/releases/download/${pkgver}/${_appimage}"
    'chirp.desktop'
    'chirp.png'
)

sha256sums=('c8ddc88b8ea10761e0c0a9154430ca43d5cec408212981d4da16ec90ce5e8bae'
            'b70bd2d91d0277d3820010ee9d2dfe7f7b6e6d92c640cc3b51a6ec2e18be6aae'
            'aecc40abb16119e386c922ec48ee7d8bc6949ccb207ac03a7d0f620f0b9120ac')

prepare() {
    chmod +x "${_appimage}"
    "./${_appimage}" --appimage-extract >/dev/null
}

package() {
    install -d "${pkgdir}/opt/chirp"
    cp -a --no-preserve=ownership squashfs-root/. "${pkgdir}/opt/chirp/"
    # Old bundled readline breaks host shells started by CHIRP
    rm "${pkgdir}"/opt/chirp/lib/${CARCH}-linux-gnu/libreadline.so.8*
    chmod -R u+rwX,go=rX "${pkgdir}/opt/chirp"

    sed -i '/^APPDIR_EXEC_ARGS=/ s|$| $@|' "${pkgdir}/opt/chirp/AppRun.env"
    grep -q '^APPDIR_EXEC_ARGS=.* \$@$' "${pkgdir}/opt/chirp/AppRun.env"

    install -d "${pkgdir}/usr/bin"
    printf '#!/bin/sh\nexec /opt/chirp/AppRun "$@"\n' > "${pkgdir}/usr/bin/chirp"
    chmod 755 "${pkgdir}/usr/bin/chirp"

    install -Dm644 chirp.desktop "${pkgdir}/usr/share/applications/chirp.desktop"
    install -Dm644 chirp.png "${pkgdir}/usr/share/pixmaps/chirp.png"
}
