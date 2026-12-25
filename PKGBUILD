pkgname=omaclip-bin
pkgver=0.11.0
pkgrel=2
pkgdesc="Desktop clipboard manager with secure mesh sync — peers auto-discover and share clipboards across your local network"
arch=('x86_64' 'aarch64')
url="https://github.com/rhemvi/omaclip"
license=('MIT')
depends=('gtk3' 'webkit2gtk-4.1')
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
sha256sums_x86_64=('3c79231d7112d317013b1752258e1c39363b00b20de0ddf15fb03e9339c4fad6')
sha256sums_aarch64=('c618c3d64ef6589599289ce8fbb73e525463b70e861acb2066376a0c32a338ab')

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
