# Maintainer: Ichi-Kawaii <https://github.com/Ichi-Kawaii>
# Made from packaging/aur/PKGBUILD.in in the esseFiN repository for each release.
pkgname=essefin-bin
pkgver=0.1.4beta
_version=0.1.4-beta
pkgrel=1
pkgdesc='A native Jellyfin client in Material style, playing with mpv'
arch=('x86_64')
url='https://github.com/esseFiN-rs/esseFiN-desktop'
license=('GPL-3.0-only')
depends=('fontconfig' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libxcb' 'libxkbcommon'
         'libxkbcommon-x11' 'mpv' 'vulkan-driver' 'vulkan-icd-loader' 'wayland')
optdepends=('org.freedesktop.secrets: keep the sign-in in the system keychain'
            'xdg-utils: keep the screen on under X11'
            'xorg-xrandr: match the refresh rate of the display to the video under X11')
provides=('essefin')
conflicts=('essefin')
# It comes stripped, and there is nothing to make a debug package from.
options=('!strip' '!debug')
source=("$url/releases/download/v$_version/essefin-$_version-linux-x86_64.tar.gz")
sha256sums=('7628cdf5a010fe775a7e96876384ab1218696adc19079479fccd6c69e40f678f')

package() {
  cd "essefin-$_version-linux-x86_64"
  install -Dm755 essefin "$pkgdir/usr/bin/essefin"
  install -Dm644 essefin.desktop "$pkgdir/usr/share/applications/essefin.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/essefin/README.md"
  install -Dm644 -t "$pkgdir/usr/share/licenses/essefin-bin" licenses.txt third-party-licenses.txt
  local size
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "icons/essefin-$size.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/essefin.png"
  done
  install -Dm644 icons/essefin.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/essefin.svg"
}
