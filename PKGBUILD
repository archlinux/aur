# Maintainer: Your Name <you@example.org>
pkgname=openrb-338-bin
pkgver=2026.1230
_upstreamver="${pkgver}.1552"
pkgrel=1
pkgdesc='ReBirth RB-338 reimplementation with standalone app, CLI and VST3 plugin'
arch=('x86_64')
url='https://github.com/pingw33n/OpenRB-338'
license=('GPL-3.0-only')
depends=('alsa-lib' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libx11' 'libxcursor' 'libxi'
         'libxkbcommon' 'libxkbcommon-x11' 'libxrandr' 'wayland')
optdepends=('vulkan-driver: Vulkan rendering in the standalone app'
            'vulkan-icd-loader: Vulkan loader for the standalone app')
provides=('openrb-338')
conflicts=('openrb-338')
options=('!strip' '!debug')
_archive="OpenRB-338-${_upstreamver}-${CARCH}-unknown-linux-gnu"
source=("${url}/releases/download/v${_upstreamver}/${_archive}.tar.gz")
sha256sums=('976558353cb644ca65aea92321228f5361fe998976aebd95a8a1ae6a7f931c69')

package() {
    cd "${srcdir}/${_archive}"

    install -Dm755 -t "${pkgdir}/usr/bin" OpenRB-338 orb orb-play
    install -Dm644 OpenRB-338.svg \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/OpenRB-338.svg"

    install -Dm644 OpenRB-338.desktop \
        "${pkgdir}/usr/share/applications/OpenRB-338.desktop"
    sed -i -e 's|^Exec=.*|Exec=OpenRB-338 %f|' -e 's|^Icon=.*|Icon=OpenRB-338|' \
        "${pkgdir}/usr/share/applications/OpenRB-338.desktop"

    install -d "${pkgdir}/usr/lib/vst3"
    cp -a --no-preserve=ownership plugins/OpenRB-338.vst3 "${pkgdir}/usr/lib/vst3/"
}
