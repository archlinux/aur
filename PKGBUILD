# Maintainer: Sentria <admin@sentrialabs.com>

pkgname=maryanne-bin
pkgver=4.8.2
pkgrel=25
pkgdesc='Maryanne: EPUB & PDF reader with natural voice read-aloud'
arch=('x86_64')
url='https://maryanne.app'
license=('custom')
options=('!strip')
depends=('gtk3' 'gstreamer' 'gst-plugins-base' 'libsecret')
release_repo='finnvyrn/maryanne-releases'
source_x86_64=("maryanne-${pkgver}-${pkgrel}-x86_64.AppImage::https://github.com/${release_repo}/releases/download/v${pkgver}/Maryanne-x86_64.AppImage")

source=(
  "maryanne-${pkgver}-${pkgrel}.desktop::https://github.com/${release_repo}/releases/download/v${pkgver}/maryanne.desktop"
  "maryanne-${pkgver}-${pkgrel}.png::https://github.com/${release_repo}/releases/download/v${pkgver}/maryanne.png"
)
sha256sums_x86_64=('f707cd02669fc5b2dca3c8023fb243470449b8484e6672735e45867135a8a9a4')

sha256sums=(
  '95d45120b42db100bbf316c828d3a49f4b3486c128daaf7c0a11b4a8734f7c15'
  'fcb01a4f72fa0b67e567dd83984c40e6d46f31ddcafb1f8ada3d2f779c9c9767'
)

package() {
  if [[ "${CARCH}" == 'x86_64' ]]; then
    install -Dm755 "maryanne-${pkgver}-${pkgrel}-x86_64.AppImage" "${pkgdir}/opt/maryanne/Maryanne-x86_64.AppImage"
    install -d "${pkgdir}/usr/bin"
    ln -s /opt/maryanne/Maryanne-x86_64.AppImage "${pkgdir}/usr/bin/maryanne"
  
  fi
  install -Dm644 "maryanne-${pkgver}-${pkgrel}.png" "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/maryanne.png"
  install -d "${pkgdir}/usr/share/applications"
  sed -e 's|^Icon=.*|Icon=/usr/share/icons/hicolor/1024x1024/apps/maryanne.png|' \
    -e '/^Exec=/a TryExec=maryanne' \
    "maryanne-${pkgver}-${pkgrel}.desktop" > "${pkgdir}/usr/share/applications/maryanne.desktop"
}
