# Maintainer: Kolimi <ci@kolimi.local>
pkgname=kolimi-desktop-bin
pkgver=0.8.6
pkgrel=1
pkgdesc="Kolimi desktop client: modern native Rust UI for self-hosted files and sync (prebuilt)"
arch=('x86_64')
url="https://github.com/chaitanyayeleti/kolimi"
license=('AGPL-3.0-or-later')
depends=('gtk4>=4.14')
provides=('kolimi-desktop')
conflicts=('kolimi-desktop')
options=('!strip' '!debug')
source_x86_64=("Kolimi-linux-x86_64-$pkgver.tar.gz::$url/releases/download/desktop-v$pkgver/Kolimi-linux-x86_64.tar.gz")
sha256sums_x86_64=('b215b7150efb23cb8805305be76824349b94e48192815057f32ca6d96c5d8e1e')

package() {
  local appdir="$pkgdir/usr/lib/dev.kolimi.desktop"
  install -d "$appdir" "$pkgdir/usr/bin" \
    "$pkgdir/usr/share/applications" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps" \
    "$pkgdir/usr/share/metainfo"
  cp -a "$srcdir/Kolimi/." "$appdir/"
  rm -f "$appdir/dev.kolimi.desktop.desktop" \
    "$appdir/dev.kolimi.desktop.png" \
    "$appdir/dev.kolimi.desktop.metainfo.xml"
  ln -s "../lib/dev.kolimi.desktop/Kolimi" "$pkgdir/usr/bin/Kolimi"
  ln -s "../lib/dev.kolimi.desktop/Kolimi" "$pkgdir/usr/bin/kolimi-desktop"
  install -Dm644 "$srcdir/Kolimi/dev.kolimi.desktop.desktop" \
    "$pkgdir/usr/share/applications/dev.kolimi.desktop.desktop"
  install -Dm644 "$srcdir/Kolimi/dev.kolimi.desktop.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/dev.kolimi.desktop.png"
  install -Dm644 "$srcdir/Kolimi/dev.kolimi.desktop.metainfo.xml" \
    "$pkgdir/usr/share/metainfo/dev.kolimi.desktop.metainfo.xml"
}
