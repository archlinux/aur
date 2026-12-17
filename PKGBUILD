# Maintainer: Monjaris <ziyanovruzlu750@gmail.com>
pkgname=zdotool
pkgver=0.1.0
pkgrel=1
pkgdesc="Cross-platform command-line input automation tool (Wayland backend)"
arch=('x86_64')
url="https://github.com/Monjaris/zdotool"
license=('AGPL-3.0-only')
depends=('glibc' 'gcc-libs' 'wayland')
makedepends=('xmake' 'wayland')
options=('!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        'LICENSE')
sha256sums=('SKIP'
            'd8a6cc31abc16b6748c7a21f21611f5a1ec33f67d22ca23d7da1c19b95496bee')

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    xmake f -y -m release --zdotool-plat=wayland --zdotool-wayland-input=uinput
    xmake build -j"$(nproc)" zdotool
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    install -Dm755 build/linux/x86_64/release/zdotool "${pkgdir}/usr/bin/zdotool"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
