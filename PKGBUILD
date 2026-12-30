# Maintainer: nagar

pkgname=rusty-teams-bin
pkgver=0.13.0
pkgrel=1
pkgdesc="A fast, native Microsoft Teams chat client written in Rust with GPUI (pre-built binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/danieldaeschle/rusty-teams"
license=('MIT')
depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'glib2'
    'alsa-lib'
    'fontconfig'
    'freetype2'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
    'wayland'
    'libx11'
    'vulkan-icd-loader'
    'libglvnd'
    'libpulse'
    'hicolor-icon-theme'
)
optdepends=(
    'vulkan-driver: GPU rendering (falls back to OpenGL without it)'
    'pipewire: Wayland screen sharing and audio'
    'mpv: in-app video playback'
    'xdg-utils: opening downloaded files'
    'xdg-desktop-portal: Wayland screen sharing and file dialogs'
    'chromium: web browser for sign-in'
    'firefox: web browser for sign-in'
    'org.freedesktop.secrets: store calendar credentials'
    'libxcomposite: X11 compositing and screen capture'
    'libxdamage: X11 screen capture'
    'libxext: X11 extensions'
    'libxfixes: X11 cursor and region capture'
    'libxrandr: X11 multi-monitor support'
)
optdepends_x86_64=(
    'libva: hardware video decoding'
    'ffmpeg: hardware video decoding (with libva)'
)
provides=("rusty-teams=${pkgver}")
conflicts=('rusty-teams' 'rusty-teams-git' 'teams')
options=('!strip' '!debug')

source_x86_64=("rusty-teams-${pkgver}-linux-x86_64.pkg.tar.zst::${url}/releases/download/v${pkgver}/rusty-teams-${pkgver}-linux-x86_64.pkg.tar.zst")
source_aarch64=("rusty-teams-${pkgver}-linux-aarch64.pkg.tar.zst::${url}/releases/download/v${pkgver}/rusty-teams-${pkgver}-linux-aarch64.pkg.tar.zst")
sha256sums_x86_64=('414d7eada65b0ff4f4ec693bd6478ec8161ae43ccf1340ed339b10411d5bac3e')
sha256sums_aarch64=('494a6db28b24217645283c0a052234c3e4bfa6f81dbc34bb0686b20b07a4fd83')

package() {
    cp -a --no-preserve=ownership "${srcdir}/usr" "${pkgdir}/"

    install -Dm644 "${pkgdir}/usr/share/doc/rusty-teams/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    if [[ -d "${pkgdir}/usr/share/doc/rusty-teams" ]]; then
        find "${pkgdir}/usr/share/doc/rusty-teams" -maxdepth 2 -type f \( -iname '*license*' -o -iname '*copying*' -o -iname '*third*party*' -o -iname '*notice*' \) \
            ! -name 'LICENSE' -exec mv -t "${pkgdir}/usr/share/licenses/${pkgname}/" {} +
    fi
}
