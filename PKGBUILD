pkgname=omaclip-bin
pkgver=0.12.0
pkgrel=1
pkgdesc="Desktop clipboard manager with secure mesh sync — peers auto-discover and share clipboards across your local network"
arch=('x86_64' 'aarch64')
url="https://github.com/rhemvi/omaclip"
license=('MIT')
depends=('gtk4' 'webkitgtk-6.0')
optdepends=(
  'wl-clipboard: Wayland clipboard support'
  'xclip: X11 clipboard support'
)
options=('!debug')
provides=('omaclip')
conflicts=('omaclip')
source_x86_64=("omaclip-linux-amd64-${pkgver}::${url}/releases/download/v${pkgver}/omaclip-linux-amd64")
source_aarch64=("omaclip-linux-arm64-${pkgver}::${url}/releases/download/v${pkgver}/omaclip-linux-arm64")
source=("omaclip-icon-${pkgver}.png::${url}/releases/download/v${pkgver}/appicon.png"
  "omaclip-LICENSE-${pkgver}::https://raw.githubusercontent.com/rhemvi/omaclip/v${pkgver}/LICENSE"
  "omaclip.desktop")
sha256sums=('1c86122e73de557ffc286b9c5d2b711a05d7297396ee2c3f4b4b21aa7fd6c48e'
            '436671e03fa1c9439db7bf106dc1b5bb3d9936976029df57d729517c412b8f81'
            '84ae19cfc0f1defbad548c2aade37bdfc417efb1b70070ae72e0d35af4c0bac4')
sha256sums_x86_64=('0e7b56bb492ab5008edc51ea998aa7540ccaa244d3739c0230ebad04359abbb6')
sha256sums_aarch64=('b0101fd4e4b4835b1692884a73230ff594126ae5f5d679d6c121b21e3001a867')

package() {
  if [ "$CARCH" = "x86_64" ]; then
    install -Dm755 omaclip-linux-amd64-${pkgver} "${pkgdir}/usr/bin/omaclip"
  else
    install -Dm755 omaclip-linux-arm64-${pkgver} "${pkgdir}/usr/bin/omaclip"
  fi
  install -Dm644 "omaclip-icon-${pkgver}.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/omaclip.png"
  install -Dm644 omaclip.desktop "${pkgdir}/usr/share/applications/omaclip.desktop"
  install -Dm644 "omaclip-LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/omaclip/LICENSE"
}
