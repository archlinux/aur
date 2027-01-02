# Maintainer: Ichi-Kawaii <https://github.com/Ichi-Kawaii>
# Made from packaging/aur/PKGBUILD.in in the sympHH repository for each release.
pkgname=symphh-bin
pkgver=0.0.18beta
_version=0.0.18-beta
pkgrel=1
pkgdesc='A Material-style music player for local folders, Navidrome/Subsonic and Jellyfin'
arch=('x86_64')
url='https://github.com/symphh-rs/sympHH-desktop'
license=('GPL-3.0-only')
depends=('alsa-lib' 'fontconfig' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libxcb'
         'libxkbcommon' 'libxkbcommon-x11' 'vulkan-driver' 'vulkan-icd-loader' 'wayland')
optdepends=('org.freedesktop.secrets: keep server passwords in the system keychain')
provides=('symphh')
conflicts=('symphh')
# It comes stripped, and there is nothing to make a debug package from.
options=('!strip' '!debug')
source=("$url/releases/download/v$_version/symphh-$_version-linux-x86_64.tar.gz")
sha256sums=('d08ecd209af444943723f36784b3b8283905a7665f9142a2d391e7346681554a')

package() {
  cd "symphh-$_version-linux-x86_64"
  install -Dm755 symphh "$pkgdir/usr/bin/symphh"
  install -Dm644 symphh.desktop "$pkgdir/usr/share/applications/symphh.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/symphh/README.md"
  local size
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "icons/symphh-$size.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/symphh.png"
  done
  install -Dm644 icons/symphh.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/symphh.svg"
}
