# Maintainer: VariousTrick
pkgname=lento-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Native Linux terminal Spotify TUI player powered by go-librespot"
arch=('x86_64')
url="https://github.com/VariousTrick/lento"
license=('MIT')
depends=('go-librespot')
optdepends=(
    'pipewire-pulse: default audio output backend'
    'pulseaudio: alternative audio output backend'
    'noto-fonts-cjk: CJK font support for fullscreen lyrics view'
)
provides=('lento')
conflicts=('lento')
options=('!strip')
source=("https://github.com/VariousTrick/lento/releases/download/v${pkgver}/lento-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('b98b0bcfc0ee5c5997a75dac0b36861278072a5463a6f80b9d62cbde5b6e2678')

package() {
    install -Dm755 "${srcdir}/lento" "${pkgdir}/usr/bin/lento"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 "${srcdir}/CHANGELOG.md" "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG.md"
}
