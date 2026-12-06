# Maintainer: Vaspyyy <lolbautz2 at gmail dot com>
pkgname=punypdf-bin
_name=punypdf
pkgver=1.0.0
pkgrel=1
pkgdesc="A fast, quiet PDF, EPUB and Markdown reader (official Linux binary)"
arch=('x86_64')
url="https://github.com/Vaspyyy/punypdf"
license=('AGPL-3.0-or-later')
depends=('fontconfig' 'freetype2' 'libxkbcommon' 'libxkbcommon-x11' 'libxcb' 'wayland' 'vulkan-icd-loader'
         'hicolor-icon-theme' 'gcc-libs' 'glibc')
optdepends=('xdg-desktop-portal: the file picker, "Show in folder" and printing'
            'libjpeg-turbo: accelerated AVX2 JPEG decoding for scanned PDFs and manga')
provides=("$_name")
conflicts=("$_name")
options=('!strip' '!debug')
source=("${_name}-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz::${url}/releases/download/v${pkgver}/${_name}-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('7bea96c40b0b3fb4d081088a3c12447ae9a8d17925e85e77364695d4c6a56d15')

package() {
    local _dir="${srcdir}/${_name}-v${pkgver}-x86_64-unknown-linux-gnu"
    local _id="io.github.vaspyyy.punypdf"

    install -Dm755 "${_dir}/punypdf" "${pkgdir}/usr/bin/punypdf"
    install -Dm644 "${_dir}/${_id}.desktop" "${pkgdir}/usr/share/applications/${_id}.desktop"
    install -Dm644 "${_dir}/${_id}.metainfo.xml" "${pkgdir}/usr/share/metainfo/${_id}.metainfo.xml"
    install -Dm644 "${_dir}/icon.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_id}.svg"
    for size in 16 24 32 48 64 128 256 512; do
        if [ -f "${_dir}/icons/${size}x${size}/${_id}.png" ]; then
            install -Dm644 "${_dir}/icons/${size}x${size}/${_id}.png" \
                "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/${_id}.png"
        fi
    done
    install -Dm644 "${_dir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
