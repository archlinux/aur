# Maintainer: Mahmoud Al Nagar <your-email@example.com>
pkgname=rusty-teams-bin
pkgver=0.9.0
pkgrel=1
pkgdesc="A fast, native Microsoft Teams chat client written in Rust with GPUI (pre-built binary)"
arch=('x86_64')
url="https://github.com/danieldaeschle/rusty-teams"
license=('MIT')
depends=(
    'glibc>=2.35'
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
    'mesa: hardware-accelerated rendering'
    'pipewire: Wayland screen sharing and audio'
    'libva: hardware video decoding'
    'xdg-desktop-portal: Wayland screen sharing and file dialogs'
    'libxcomposite: X11 compositing and screen capture'
    'libxdamage: X11 screen capture'
    'libxext: X11 extensions'
    'libxfixes: X11 cursor and region capture'
    'libxrandr: X11 multi-monitor support'
)
provides=('rusty-teams')
conflicts=('rusty-teams' 'rusty-teams-git' 'teams')
source=("rusty-teams-${pkgver}-linux-x86_64.pkg.tar.zst::${url}/releases/download/v${pkgver}/rusty-teams-${pkgver}-linux-x86_64.pkg.tar.zst")
sha256sums=('61930373fbd6a5aca8e8640c35a096f90be8039106c7d2910a7d9f0c03bbaa58')

package() {
    cp -r --no-preserve=ownership "${srcdir}/usr" "${pkgdir}/"

    install -Dm644 "${pkgdir}/usr/share/doc/rusty-teams/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
