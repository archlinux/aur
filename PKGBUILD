# Maintainer: mengh04 <mengh04@users.noreply.github.com>
pkgname=shotori-bin
_pkgname=shotori
pkgver=0.23.1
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
    'xdg-desktop-portal: native Save As dialog and portal recording'
    'ffmpeg: export a recording as GIF'
    'gstreamer: portal recording pipeline tools'
    'gst-plugin-pipewire: portal recording source'
    'gst-plugin-va: portal recording with a VA hardware encoder'
    'gst-plugins-base-libs: portal recording video rate and audio conversion'
    'gst-plugins-good: portal recording MP4 muxer and PulseAudio input'
    'gst-plugins-bad: portal recording codec parsers and FDK AAC audio'
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/shotori-screenshot/shotori/releases/download/v${pkgver}/shotori-v${pkgver}-x86_64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/shotori-screenshot/shotori/releases/download/v${pkgver}/shotori-v${pkgver}-aarch64.tar.gz")
sha256sums_x86_64=('be72128c238a95878184d1b84afbe321d35fa748d390595cd98516756f43b313')
sha256sums_aarch64=('d42b36a63490db734a73fa0abcffd06403c839a6d1e410e036ee59fc457f9d1c')

package() {
    install -Dm0755 "${srcdir}/${_pkgname}" -t "${pkgdir}/usr/bin/"
    install -Dm0644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    DESTDIR="${pkgdir}" sh "${srcdir}/scripts/install-desktop.sh" /usr
}
