# Maintainer: Fred Junior <https://github.com/fredjunior54>
pkgname=clipwire-bin
pkgver=0.1.21
pkgrel=1
pkgdesc="Sync the clipboard across Linux machines over TLS"
arch=('x86_64')
url="https://github.com/fredjunior54/clipwire"
license=('MIT')
depends=('glibc' 'libgcc' 'hicolor-icon-theme' 'libglvnd' 'libxkbcommon'
         'libxkbcommon-x11' 'wayland' 'libx11' 'libxcursor' 'libxi')
optdepends=('wl-clipboard: clipboard access on Wayland'
            'xclip: clipboard access on X11')
options=('!strip' '!debug')
provides=("clipwire=$pkgver")
conflicts=('clipwire')
source=("${url}/releases/download/v${pkgver}/clipwire-${pkgver}-linux-${CARCH}.tar.gz"
        "clipwire-${pkgver}-icon.png::https://raw.githubusercontent.com/fredjunior54/clipwire/v${pkgver}/assets/icon.png"
        'clipwire.desktop')
sha256sums=(
    '1b9ddabf622d44190c530b865be53f124f771e3d1c06fe3523c1519b744fcfcc'
    'ab104544dc906ce9a4b5ca5587b7f2bcc24d0f8e7d56f4294d91801f74d843fc'
    'c87d2801e5fbb64816b2daf5c7dba0956b25df78d6fb85a60e4c52f42c412913'
)

package() {
    install -Dm755 "${srcdir}/clipwire" "${pkgdir}/usr/bin/clipwire"
    install -Dm644 "${srcdir}/clipwire.desktop" "${pkgdir}/usr/share/applications/clipwire.desktop"
    install -Dm644 "${srcdir}/clipwire-${pkgver}-icon.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/clipwire.png"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" "${srcdir}"/licenses/*.txt
}
