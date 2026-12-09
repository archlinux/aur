# Maintainer: Paco Navarrete <paco.j.navarrete@gmail.com>

pkgname=kagan-appimage
pkgver=0.21.0
pkgrel=1
pkgdesc='Desktop app for coding with agents'
arch=('x86_64' 'aarch64')
url='https://kagan.sh/'
license=('Apache-2.0')
depends=('webkit2gtk-4.1' 'libxkbcommon-x11' 'hicolor-icon-theme')
provides=('kagan')
conflicts=('kagan' 'kagan-bin')
options=('!strip' '!debug')
source_x86_64=("kagan-$pkgver-x86_64.AppImage::https://github.com/kagan-sh/kagan/releases/download/v$pkgver/kagan_${pkgver}_x86_64.AppImage")
source_aarch64=("kagan-$pkgver-aarch64.AppImage::https://github.com/kagan-sh/kagan/releases/download/v$pkgver/kagan_${pkgver}_aarch64.AppImage")
sha256sums_x86_64=('19e3357bf2f1c2d54e04950850e2188b6e81d6de31ac7217b2838a01797103a9')
sha256sums_aarch64=('1790756b43459a5ed9266784c161c57c8f1fd2060d80f7fe4a743d2d8388a902')

package() {
  case "$CARCH" in
    x86_64) local img="kagan-${pkgver}-x86_64.AppImage" ;;
    aarch64) local img="kagan-${pkgver}-aarch64.AppImage" ;;
  esac
  cd "$srcdir"
  chmod +x "$img"
  "./$img" --appimage-extract > /dev/null
  # usr/ is the same tree the .deb carries; AppRun and the root copies of the
  # desktop file and icon are the AppImage runtime's own plumbing.
  cp -a squashfs-root/usr "$pkgdir/"
  # The AppImage's usr/lib64 is an empty directory, and the filesystem package
  # already owns that path as a symlink to lib.
  find "$pkgdir" -type d -empty -delete
  # Extraction leaves the builder's own modes; a package is read by everyone.
  chmod -R a+rX "$pkgdir"
}
