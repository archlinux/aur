# Maintainer: StillMisty <1772797842@qq.com>
# AUR binary package: downloads the official Linux x64 release tarball.
# Update with `python3 tool/ci/update_aur.py --version <ver> --sha256 <sum>`.
pkgname=molia-bin
_releasever=0.5.0
pkgver=0.5.0
pkgrel=1
pkgdesc="Multi-source music player with local playback, lyrics and LX sources"
arch=('x86_64')
url="https://github.com/StillMisty/molia"
license=('Apache-2.0')
depends=(
  'gtk3'
  'libx11'
  'libxi'
  'mpv'
  'libsecret'
  'xdg-utils'
  'desktop-file-utils'
)
optdepends=(
  'gnome-shell-extension-appindicator: tray icon in GNOME'
)
provides=('molia')
conflicts=('molia')
options=('!strip' '!debug')
source=("molia-${_releasever}-linux-x64.tar.gz::${url}/releases/download/v${_releasever}/molia-${_releasever}-linux-x64.tar.gz")
sha256sums=('d03f079bdb6bd32f4f712a020e3f6dd6fb716572f2d46c6dc2a490b4f929a19c')
install="${pkgname}.install"

package() {
  local src="$srcdir/molia-${_releasever}-linux-x64"

  install -dm755 "$pkgdir/opt/molia"
  cp -a "$src/molia" "$src/lib" "$src/data" "$pkgdir/opt/molia/"

  install -dm755 "$pkgdir/usr/bin"
  ln -s /opt/molia/molia "$pkgdir/usr/bin/molia"

  install -Dm644 "$src/share/applications/top.stillmisty.molia.desktop" \
    "$pkgdir/usr/share/applications/top.stillmisty.molia.desktop"
  install -dm755 "$pkgdir/usr/share/icons"
  cp -a "$src/share/icons/hicolor" "$pkgdir/usr/share/icons/"
}
