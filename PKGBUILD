# Maintainer: SHORiN-KiWATA <fcl709@outlook.com>
pkgname=videofm-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Listen to Bilibili and YouTube videos, with playlists, favorites and a command line'
arch=('x86_64')
url='https://github.com/SHORiN-KiWATA/videofm'
license=('MIT' 'MPL-2.0' 'Apache-2.0' 'BSD-3-Clause' 'ISC' 'Unicode-3.0' 'Zlib' 'LicenseRef-FDK-AAC')
depends=('alsa-lib' 'glibc' 'libgcc' 'hicolor-icon-theme' 'fontconfig' 'wayland' 'libxkbcommon')
optdepends=(
  'yt-dlp: YouTube support'
  'mpv: watch videos'
  'ffmpeg: download videos'
  'xdg-utils: open links in the browser'
  'xdg-desktop-portal: choose where to save files'
  'libx11: run under X11'
  'libxcursor: run under X11'
  'libxi: run under X11'
  'libxkbcommon-x11: run under X11'
)
provides=("videofm=$pkgver")
conflicts=('videofm')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/videofm-$pkgver-linux-x86_64.tar.gz")
sha256sums=('3f8131e8c9b836cf202cc91a0dcba934a46fd921c43f7d007bb921cf9df4aba3')

package() {
  cd "videofm-$pkgver-linux-x86_64"
  install -Dm755 videofm -t "$pkgdir/usr/bin"
  install -Dm644 videofm.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE THIRD-PARTY-LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname"
  local size
  for size in 48 128 256 512; do
    install -Dm644 "icons/$size.png" "$pkgdir/usr/share/icons/hicolor/${size}x$size/apps/videofm.png"
  done
}
