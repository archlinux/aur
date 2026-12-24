# Maintainer: nagar

pkgname=rusty-teams-bin
pkgver=0.12.0
pkgrel=1
pkgdesc="A fast, native Microsoft Teams chat client written in Rust with GPUI (pre-built binary)"
arch=('x86_64')
url="https://github.com/danieldaeschle/rusty-teams"
license=('MIT')
depends=(
    'glibc'
    'gcc-libs'
    'glib2'
    'alsa-lib'
    'fontconfig'
    'freetype2'
    'libxcb'
    'libxkbcommon'
    'wayland'
    'libx11'
    'vulkan-icd-loader'
    'libglvnd'
    'libpulse'
)
optdepends=(
    'vulkan-driver: GPU rendering (required to start)'
    'pipewire: Wayland screen sharing and audio'
    'libva: hardware video decoding'
    'xdg-desktop-portal: Wayland screen sharing and file dialogs'
    'libxcomposite: X11 compositing and screen capture'
    'libxdamage: X11 screen capture'
    'libxext: X11 extensions'
    'libxfixes: X11 cursor and region capture'
    'libxrandr: X11 multi-monitor support'
)
provides=("rusty-teams=${pkgver}")
conflicts=('rusty-teams' 'rusty-teams-git' 'teams')
options=('!strip' '!debug')

source_x86_64=("rusty-teams-${pkgver}-linux-x86_64.pkg.tar.zst::${url}/releases/download/v${pkgver}/rusty-teams-${pkgver}-linux-x86_64.pkg.tar.zst")
sha256sums_x86_64=('8fb5592138d64ba328b971eed6fb30ee7d78120c935f34ba93891d3ba13b092d')

package() {
    cp -a --no-preserve=ownership "${srcdir}/usr" "${pkgdir}/"

    install -Dm644 "${pkgdir}/usr/share/doc/rusty-teams/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
