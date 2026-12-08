# Maintainer: Fred Junior <https://github.com/fredjunior54>
pkgname=clipwire-bin
pkgver=0.1.23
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
source=("${url}/releases/download/v${pkgver}/clipwire-${pkgver}-linux-${CARCH}.tar.gz")
sha256sums=('12a8abd816f75ed8100a80a6e10d742e6bf811ef0c515c4f76cd0b5eb8b058cf')

package() {
    install -Dm755 "${srcdir}/clipwire" "${pkgdir}/usr/bin/clipwire"
    install -Dm644 "${srcdir}/clipwire.desktop" "${pkgdir}/usr/share/applications/clipwire.desktop"
    install -Dm644 "${srcdir}/clipwire.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/clipwire.png"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" "${srcdir}"/licenses/*.txt
}
