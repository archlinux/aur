# Maintainer: systemlayer <174369883+systemlayer@users.noreply.github.com>
pkgname=raptor-cage-bin
pkgver=1.0.9
pkgrel=1
pkgdesc='Your machine, your games, your rules'
url='https://github.com/systemlayer/raptor-cage'
source_x86_64=("https://github.com/systemlayer/raptor-cage/releases/download/1.0.9-2612262136/raptor-cage-1.0.9-2612262136.tgz")
arch=('x86_64')
license=('MIT')
depends=(
  bubblewrap
  bash
  coreutils
  dbus
  desktop-file-utils
  diffutils
  freetype2
  gdk-pixbuf2
  glibc
  hicolor-icon-theme
  libgcc
  libxcrypt
  libxcrypt-compat
  libxkbcommon-x11
  lsb-release
  lsof
  nss
  python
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
  lib32-fontconfig
  lib32-gcc-libs
  lib32-glibc
  lib32-libgl
  lib32-libgpg-error
  lib32-libnm
  lib32-libva
  lib32-libx11
  lib32-libxcrypt
  lib32-libxcrypt-compat
  lib32-libxinerama
  lib32-libxss
  lib32-nss
  lib32-pipewire
  lib32-systemd
  lib32-vulkan-driver
  lib32-vulkan-icd-loader
)
optdepends=('mangohud: vulkan overlay' 'gamescope: spoof resolutions and limit framerates')
sha256sums_x86_64=('75f04d557b7d671525f76aab5722a3ccff66378c49b744418bd6a80ae0d5094a')

package() {
  cd "$srcdir/"
  install -Dm755 rcage "${pkgdir}/usr/bin/rcage"
}
