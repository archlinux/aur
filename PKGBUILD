# Maintainer: omartelo <meopedevts@proton.me>
# Rendered by scripts/packages.sh and pushed to the AUR by packages.yml: edit it
# in gockup's repository, never the AUR copy.
pkgname=gockup-bin
pkgver=0.6.2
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
sha256sums_x86_64=('a748b5a9c16ca4001624fa0cd5f88d9bfa573f64774bec8cab377a110bc759b9')
sha256sums_aarch64=('023a017270f76ba0e9550a17b52f26906f742ac2705d2152e0849e484552c249')

package() {
  install -Dm755 gockup "${pkgdir}/usr/bin/gockup"
  install -Dm644 gockup.desktop "${pkgdir}/usr/share/applications/gockup.desktop"
  install -Dm644 gockup.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/gockup.svg"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE LICENSE-lobe-icons
}
