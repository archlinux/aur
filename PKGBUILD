# Maintainer: omartelo <meopedevts@proton.me>
# Rendered by scripts/packages.sh and pushed to the AUR by packages.yml: edit it
# in gockup's repository, never the AUR copy.
pkgname=gockup-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Mockups drawn with your real Gio components, by your model over MCP"
arch=('x86_64' 'aarch64')
url="https://github.com/lichdotdev/gockup"
license=('MIT')
provides=('gockup')
conflicts=('gockup')
depends=('glibc' 'libglvnd' 'wayland' 'libxkbcommon' 'libxkbcommon-x11' 'libx11' 'libxcursor' 'libxfixes')
optdepends=('go: add your own design system'
            'xdg-desktop-portal: the export and import dialogs')
options=('!strip' '!debug')
source_x86_64=("gockup-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/gockup_linux_amd64.tar.gz")
source_aarch64=("gockup-${pkgver}-aarch64.tar.gz::${url}/releases/download/v${pkgver}/gockup_linux_arm64.tar.gz")
sha256sums_x86_64=('9002e79e1465a17463e4865883dce68053d3e86b3618fa93403b836a6d292ab0')
sha256sums_aarch64=('ef2a3ad18f2e12370aac295b96e6df2d20461bc3e5f698ff107c1631abc3fc50')

package() {
  install -Dm755 gockup "${pkgdir}/usr/bin/gockup"
  install -Dm644 gockup.desktop "${pkgdir}/usr/share/applications/gockup.desktop"
  install -Dm644 gockup.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/gockup.svg"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE LICENSE-lobe-icons
}
