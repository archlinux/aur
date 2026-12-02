# Maintainer: Marco Ziliani (rylos)
pkgname=ryfile-bin
_pkgname=ryfile
pkgver=0.8.0
pkgrel=1
pkgdesc='Fast file manager for the Linux desktop in pure Rust: tabs, dual pane, SMB, SFTP and MTP, archives as folders, eza icons (prebuilt)'
arch=(x86_64)
url='https://github.com/rylos/ryfile'
license=('AGPL-3.0-or-later')
depends=(gcc-libs glibc libxkbcommon libglvnd libarchive hicolor-icon-theme)
optdepends=(
  'wayland: native Wayland window'
  'libx11: X11 window'
  'libxcursor: X11 window'
  'libxrandr: X11 window'
  'libxi: X11 window'
  'udisks2: mount and eject drives from the sidebar'
  'libheif: HEIC/HEIF photos'
  'ffmpegthumbnailer: video thumbnails'
  'ffmpeg: codecs and bitrate in the info panel'
  'unrar: extract RAR archives'
  '7zip: extract 7z archives and protected ones'
  'libnotify: desktop notifications when long transfers end'
)
provides=(ryfile)
conflicts=(ryfile ryfile-git)
options=(!strip !debug)
source=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
sha256sums=('844c79313a4d1f954750b0bf4d1babbcf69beca1c9e5ecde5d5ff6d005e082a3')

package() {
  cd "$_pkgname-$pkgver-x86_64-linux"
  install -Dm755 ryfile "$pkgdir/usr/bin/ryfile"
  install -Dm644 ryfile.desktop "$pkgdir/usr/share/applications/ryfile.desktop"
  install -Dm644 ryfile.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/ryfile.svg"
  install -Dm644 ryfile.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/ryfile.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
