# Maintainer: Paco Navarrete <paco.j.navarrete@gmail.com>

pkgname=kagan-appimage
pkgver=0.26.2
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
sha256sums_x86_64=('0427551229d521ae80c488426e559deb6b823ec38b0c5fdece71dde8fce632c2')
sha256sums_aarch64=('9447ea141246d05f11254f2c91b437c6dcac0edca1dc15f2c5b7bfdda6a16818')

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
