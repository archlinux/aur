# Maintainer: Monjaris <ziyanovruzlu750@gmail.com>
pkgname=zdotool-git
_pkgname=zdotool
pkgver=r1.g0000000
pkgrel=3
pkgdesc="Cross-platform command-line input automation tool (Wayland backend)"
arch=('x86_64')
url="https://github.com/Monjaris/zdotool"
license=('AGPL-3.0-only')
depends=('glibc' 'gcc-libs' 'wayland')
makedepends=('git' 'xmake' 'wayland')
provides=('zdotool')
conflicts=('zdotool')
options=('!debug')
source=("${_pkgname}::git+${url}.git"
        'LICENSE')
sha256sums=('SKIP'
            'd8a6cc31abc16b6748c7a21f21611f5a1ec33f67d22ca23d7da1c19b95496bee')

pkgver() {
    cd "${srcdir}/${_pkgname}"
    printf 'r%s.g%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd "${srcdir}/${_pkgname}"
    xmake f -y -m release --zdotool-plat=wayland --zdotool-wayland-input=uinput
    xmake build -j"$(nproc)" zdotool
}

package() {
    cd "${srcdir}/${_pkgname}"
    install -Dm755 build/linux/x86_64/release/zdotool "${pkgdir}/usr/bin/zdotool"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
