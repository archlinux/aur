# Maintainer: itsflame <post0877@gmail.com>
pkgname=typebeat-bin
pkgver=0.0.0
pkgrel=1
pkgdesc="the free lyric typing rhythm game"
arch=('x86_64')
url="https://typebeat.sh"
license=('custom')
depends=('fuse2' 'hicolor-icon-theme')
options=('!strip')
source=("typebeat-linux.AppImage::https://typebeat.sh/download/game-linux"
        "typebeat.desktop")
sha256sums=('SKIP'
            'SKIP')

prepare() {
  chmod +x "$srcdir/typebeat-linux.AppImage"
  rm -rf "$srcdir/squashfs-root"
  "$srcdir/typebeat-linux.AppImage" --appimage-extract >/dev/null
}

package() {
  install -Dm755 "$srcdir/typebeat-linux.AppImage" "$pkgdir/opt/typebeat/typebeat-linux.AppImage"

  install -Dm644 "$srcdir/typebeat.desktop" "$pkgdir/usr/share/applications/typebeat.desktop"

  local icon_src=""
  if [[ -f "$srcdir/squashfs-root/.DirIcon" ]] && file "$srcdir/squashfs-root/.DirIcon" | grep -qiE 'PNG|SVG|image'; then
    icon_src="$srcdir/squashfs-root/.DirIcon"
  else
    icon_src=$(find "$srcdir/squashfs-root" -maxdepth 2 -type f \( -name "*.png" -o -name "*.svg" \) | head -n 1)
  fi

  if [[ -n "$icon_src" ]]; then
    install -Dm644 "$icon_src" "$pkgdir/usr/share/pixmaps/typebeat.png"
  fi
}
