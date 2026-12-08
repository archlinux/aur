# Maintainer: Carlos Prieto <prietus@live.com>

pkgname=livefetch-bin
_pkgname=livefetch
pkgver=0.3.0
pkgrel=1
pkgdesc="Fastfetch-style system info with animated logos (kitty, iTerm2, sixel)"
arch=('x86_64')
url="https://github.com/prietus/livefetch"
license=('MIT')
depends=('glibc' 'gcc-libs' 'libwebp')
optdepends=(
    'pciutils: GPU detection'
    'iproute2: local IP detection'
    'procps-ng: window manager and audio server detection'
    'glib2: GTK theme, icons and font (gsettings)'
    'xorg-xprop: window manager name on X11'
    'xorg-xrandr: display resolution on X11'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('268b349bbc5f6ba12ddf63a78b7413b459b7474591171cea2b29c17b4bf340e4')

package() {
    cd "${_pkgname}-v${pkgver}-linux-x86_64"
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 livefetch.1 "${pkgdir}/usr/share/man/man1/${_pkgname}.1"
    install -Dm644 completions/livefetch.bash "${pkgdir}/usr/share/bash-completion/completions/${_pkgname}"
    install -Dm644 completions/_livefetch "${pkgdir}/usr/share/zsh/site-functions/_${_pkgname}"
    install -Dm644 completions/livefetch.fish "${pkgdir}/usr/share/fish/vendor_completions.d/${_pkgname}.fish"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 THIRD-PARTY-LICENSES "${pkgdir}/usr/share/licenses/${_pkgname}/THIRD-PARTY-LICENSES"
}
