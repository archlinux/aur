# Maintainer: chen-shuhan <2502820816@qq.com>
# 非官方社区打包
# dwproton-bin 的 GitHub 镜像源版本: dawn.wine 直连经常 TLS 断, 改用官方 mirror 仓库
# 上游: https://github.com/dawn-winery/dwproton-mirror (官方 GitHub 镜像)
# 原始源: https://dawn.wine/dawn-winery/dwproton
# 安装路径与原包一致(/usr/share/steam/compatibilitytools.d/dwproton), 两者互斥

_pkgname=dwproton
pkgname=${_pkgname}-bin-github-mirror
_srcver=11.0-18
pkgver=${_srcver//-/_}
pkgrel=1
epoch=1
pkgdesc="Proton builds with the latest Dawn Winery fixes for gacha games, based on Proton-CachyOS. GitHub mirror source."
arch=('x86_64')
url="https://github.com/dawn-winery/dwproton-mirror"
license=('BSD-2-Clause' 'LGPL-2.1-only' 'Zlib' 'MIT' 'MPL-2.0' 'custom')
options=(!strip emptydirs)
provides=('proton' 'dwproton' 'dwproton-bin')
conflicts=('dwproton-bin')
_srcdir="${_pkgname}-${_srcver}-${CARCH}"
source=("https://github.com/dawn-winery/dwproton-mirror/releases/download/${_pkgname}-${_srcver}/${_srcdir}.tar.xz")
sha512sums=('0da303b774dcd1193419c548c02e3d6f45c2bb92a123768931465fe845fe89c61a373d775bd03f87b0b217800e747af31d314ad3bac74ced9017079bc9b72e9d')
depends=(
  bash
  coreutils
  curl
  dbus
  desktop-file-utils
  diffutils
  freetype2
  gcc-libs
  gdk-pixbuf2
  glibc
  hicolor-icon-theme
  jsoncpp
  lapack
  libogg
  libpulse
  libvdpau
  libvorbis
  libxcrypt
  libxcrypt-compat
  libxkbcommon-x11
  lsb-release
  lsof
  mpg123
  nettle3
  nss
  ntsync-autoload
  opus
  python
  rtkit
  ttf-font
  usbutils
  vulkan-driver
  vulkan-icd-loader
  xdg-user-dirs
  xorg-xrandr
  xz
)
depends_x86_64=(
  lib32-alsa-plugins
  lib32-cairo
  lib32-fontconfig
  lib32-gcc-libs
  lib32-glibc
  lib32-lcms2
  lib32-libgl
  lib32-libgpg-error
  lib32-libgudev
  lib32-libnm
  lib32-libogg
  lib32-libpulse
  lib32-libsndfile
  lib32-libusb
  lib32-libva
  lib32-libvdpau
  lib32-libvorbis
  lib32-libx11
  lib32-libxcrypt
  lib32-libxcrypt-compat
  lib32-libxinerama
  lib32-libxss
  lib32-mpg123
  lib32-nss
  lib32-opus
  lib32-pango
  lib32-pipewire
  lib32-systemd
  lib32-vulkan-driver
  lib32-vulkan-icd-loader
)
optdepends=(
  steam
  lutris
  heroic-games-launcher
  umu-launcher
  faugus-launcher
  dmemcg-booster
  gamescope
  plasma-foreground-booster
  hyprland-focused-booster
  niri-focused-booster
)

prepare() {
    sed -i -E 's/"dwproton-[^"]*"/"dwproton"/g' \
      "${srcdir}/${_srcdir}/compatibilitytool.vdf"
}

package() {
    # License
    install -d "${pkgdir}/usr/share/licenses/${pkgname}"
    mv "${srcdir}/${_srcdir}"/{PATENTS.AV1,LICENSE{,.OFL}} \
       "${pkgdir}/usr/share/licenses/${pkgname}"

    # Proton executable
    install -d "${pkgdir}/usr/share/steam/compatibilitytools.d/${_pkgname}"
    mv "${srcdir}/${_srcdir}"/* \
       "${pkgdir}/usr/share/steam/compatibilitytools.d/${_pkgname}"
}
