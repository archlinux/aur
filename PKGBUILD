# Maintainer: Cleboost <clement.balarot@gmail.com>
# Contributor: missing-aur project <https://github.com/Cleboost/missing-aur>

pkgname=dm-appimage
pkgver=0.10.8
pkgrel=1
pkgdesc="Download manager with many connections, resume, and a queue (AppImage)"
url="https://github.com/pranavo72bex/Easy-Download-Manager"
arch=("x86_64" "aarch64")
depends=("fuse2" "xdg-utils")
optdepends=("yt-dlp: downloads from sites that serve video through a player" "noto-fonts-cjk: names in Chinese, Japanese and Korean")
provides=("dm")
conflicts=("dm")
options=("!strip")
license=("GPL-3.0-or-later")

source_x86_64=("dm-appimage-${pkgver}-x86_64.AppImage::${url}/releases/download/desktop-v${pkgver}/edm_${pkgver}_x86_64.AppImage" "EDM.png::https://raw.githubusercontent.com/pranavo72bex/Easy-Download-Manager/main/assets/app-icons/128x128.png" "EDM.desktop::https://raw.githubusercontent.com/pranavo72bex/Easy-Download-Manager/main/packaging/EDM.desktop")
source_aarch64=("dm-appimage-${pkgver}-aarch64.AppImage::${url}/releases/download/desktop-v${pkgver}/edm_${pkgver}_aarch64.AppImage" "EDM.png::https://raw.githubusercontent.com/pranavo72bex/Easy-Download-Manager/main/assets/app-icons/128x128.png" "EDM.desktop::https://raw.githubusercontent.com/pranavo72bex/Easy-Download-Manager/main/packaging/EDM.desktop")
sha256sums_x86_64=('c2d972e0deb69a51e85ab5feaa2e38c8aaddedda4a3c6507cd25a15a9f593aca'
                   'de7db9f067039e208e48e1490a208cd993f89ab7bd560d3b94d903ecb92651c6'
                   'd96b011cf7648bf171c04381a524e527fa9ed62e9f36054848c9113b443bcb8d')
sha256sums_aarch64=('244890989d7afa65d2ad588c7fdc7070e5debc456ff8a6404345a7bd49628c8e'
                    'de7db9f067039e208e48e1490a208cd993f89ab7bd560d3b94d903ecb92651c6'
                    'd96b011cf7648bf171c04381a524e527fa9ed62e9f36054848c9113b443bcb8d')

prepare() {
  if [ "${CARCH}" = "x86_64" ]; then
    chmod +x "${srcdir}/dm-appimage-${pkgver}-x86_64.AppImage"
  elif [ "${CARCH}" = "aarch64" ]; then
    chmod +x "${srcdir}/dm-appimage-${pkgver}-aarch64.AppImage"
  fi
}

package() {
  if [ "${CARCH}" = "x86_64" ]; then
    install -Dm755 "${srcdir}/dm-appimage-${pkgver}-x86_64.AppImage" "${pkgdir}/opt/dm-appimage/dm.AppImage"
  elif [ "${CARCH}" = "aarch64" ]; then
    install -Dm755 "${srcdir}/dm-appimage-${pkgver}-aarch64.AppImage" "${pkgdir}/opt/dm-appimage/dm.AppImage"
  fi
  install -dm755 "${pkgdir}/usr/bin"
  ln -sf "/opt/dm-appimage/dm.AppImage" "${pkgdir}/usr/bin/EDM"
  ln -sf "/opt/dm-appimage/dm.AppImage" "${pkgdir}/usr/bin/dm"
  install -Dm644 "${srcdir}/EDM.png" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/EDM.png"
  install -Dm644 "${srcdir}/EDM.desktop" "${pkgdir}/usr/share/applications/EDM.desktop"
}

