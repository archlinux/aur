# Maintainer: Your Name <you@example.org>
pkgname=openrb-338-bin
pkgver=2026.1204.1105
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
_archive="OpenRB-338-${pkgver}-${CARCH}-unknown-linux-gnu"
source=("${url}/releases/download/v${pkgver}/${_archive}.tar.gz")
sha256sums=('ff6b1433758d4c05e974b00940112a65eee6f5b3b130e1b83c91d2089c5aa0cd')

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
