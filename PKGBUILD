# Maintainer: Radhey Kalra <radheykalra901@gmail.com>
pkgname=boxbox-bin
pkgver=0.5.0
pkgrel=1
pkgdesc='Native Linux file manager for local files and self-hosted BoxBox servers'
arch=('x86_64')
url='https://github.com/jR4dh3y/BoxBox'
license=('MIT')
depends=('gcc-libs' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
         'vulkan-icd-loader' 'wayland' 'fontconfig' 'freetype2' 'glib2'
         'xdg-utils' 'hicolor-icon-theme')
optdepends=('udisks2: disks and removable drives in the sidebar'
            'gvfs: phones and network locations'
            'gvfs-smb: SMB shares'
            'gvfs-mtp: phones over MTP'
            'xclip: X11 file clipboard'
            'ffmpeg: video thumbnails'
            'poppler: PDF thumbnails'
            'poppler-glib: PDF pages in Quick Look'
            'gst-plugins-base: video and audio in Quick Look'
            'gst-plugins-good: more video and audio formats in Quick Look'
            'gst-libav: H.264, HEVC and other video formats in Quick Look'
            'libarchive: Extract and Extract to… for archives')
provides=('boxbox')
conflicts=('boxbox')
options=('!debug')
# The AUR workflow replaces this with the released archive checksum.
_archive_sha256=e7d0ddbf6cc73c01ffdcba412090d73bc0e6bd67bb58814c00afcfb7b0fec5bf
source=("$url/releases/download/v$pkgver/boxbox-desktop-v$pkgver-linux-amd64.tar.gz")
sha256sums=("$_archive_sha256")

package() {
  cd "boxbox-desktop-v$pkgver-linux-amd64"
  install -Dm755 boxbox "$pkgdir/usr/bin/boxbox"
  if [[ -f dev.radhey.BoxBox.desktop ]]; then
    desktop_id=dev.radhey.BoxBox
    if [[ -f dev.radhey.BoxBox.metainfo.xml ]]; then
      install -Dm644 dev.radhey.BoxBox.metainfo.xml "$pkgdir/usr/share/metainfo/dev.radhey.BoxBox.metainfo.xml"
    fi
  else
    desktop_id=io.boxbox
  fi
  install -dm755 "$pkgdir/usr/share/applications"
  sed 's|@EXEC@|/usr/bin/boxbox|' "$desktop_id.desktop" > "$pkgdir/usr/share/applications/$desktop_id.desktop"
  icon_id=$desktop_id
  [[ "$desktop_id" != io.boxbox ]] || icon_id=io.boxbox.desktop
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "icons/$size.png" "$pkgdir/usr/share/icons/hicolor/${size}x$size/apps/$icon_id.png"
  done
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
