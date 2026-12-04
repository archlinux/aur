# Maintainer: mengh04 <mengh04@users.noreply.github.com>
pkgname=shotori-bin
_pkgname=shotori
pkgver=0.20.1
pkgrel=1
pkgdesc="Wayland-native screenshot tool with annotations, pins, long-capture, and on-device OCR (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://shotori.mengh04.top"
license=('MIT')
depends=(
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
sha256sums_x86_64=('0fc666f43ef66fc50ec9ee383a820d7eb37a51d58a3fd93581377a7d0515c1cb')
sha256sums_aarch64=('61a69c5052c1d5376b26b78a3fa2fc004076a9b3050bc9a00d1863271e969055')

package() {
    install -Dm0755 "${srcdir}/${_pkgname}" -t "${pkgdir}/usr/bin/"
    install -Dm0644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    DESTDIR="${pkgdir}" sh "${srcdir}/scripts/install-desktop.sh" /usr
}
