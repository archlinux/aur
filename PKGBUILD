# Maintainer: mengh04 <mengh04@users.noreply.github.com>
pkgname=shotori-bin
_pkgname=shotori
pkgver=0.21.1
pkgrel=1
pkgdesc="Wayland-native screenshot tool with annotations, pins, long-capture, and on-device OCR (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://shotori.mengh04.top"
license=('MIT')
depends=(
    'gtk4>=4.14'
    'gtk4-layer-shell'
    'gcc-libs'
    'glibc'
    'hicolor-icon-theme'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
    'vulkan-icd-loader'
    'wayland'
)
optdepends=(
    'vulkan-driver: GPU rendering backend'
    'xdg-desktop-portal: native Save As file dialog'
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/shotori-screenshot/shotori/releases/download/v${pkgver}/shotori-v${pkgver}-x86_64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/shotori-screenshot/shotori/releases/download/v${pkgver}/shotori-v${pkgver}-aarch64.tar.gz")
sha256sums_x86_64=('7c96c904c6a689055634efba6f2a8cf61f46c5664745f77b5b6b65f6cad317d9')
sha256sums_aarch64=('9e2de554f2f1b6f9980f1ddb84fa2f3431d37826442f6ad23714df98375235e3')

package() {
    install -Dm0755 "${srcdir}/${_pkgname}" -t "${pkgdir}/usr/bin/"
    install -Dm0644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    DESTDIR="${pkgdir}" sh "${srcdir}/scripts/install-desktop.sh" /usr
}
