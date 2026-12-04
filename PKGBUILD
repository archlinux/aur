# Maintainer: Jozef Gaal <preklady@mayday.sk>
pkgname=orphycleaner
pkgver=2.1.0
pkgrel=1
pkgdesc="GUI tool to find and clean up orphaned and unused app folders in your home directory"
arch=('any')
url="https://github.com/dodog/orphycleaner"
license=('AGPL-3.0-or-later')
depends=('python' 'python-gobject' 'gtk4' 'libadwaita' 'glib2' 'hicolor-icon-theme')
optdepends=('yay: description lookups for AUR packages'
            'paru: description lookups for AUR packages'
            'flatpak: detect Flatpak applications and their leftover data'
            'snapd: detect Snap applications and their leftover data'
            'xdg-utils: "Open Folder" action (xdg-open)')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f8865b4606c452a2fc33bb368c0da3f3a3d468e2a7414e8320b29c821c41c58b')

_appid=sk.mayday.OrphyCleaner

package() {
  cd "$srcdir/$pkgname-$pkgver"

  install -Dm755 orphycleaner.py "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "$_appid.desktop" "$pkgdir/usr/share/applications/$_appid.desktop"
  install -Dm644 "$_appid.metainfo.xml" "$pkgdir/usr/share/metainfo/$_appid.metainfo.xml"

  install -Dm644 "icons/$_appid.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_appid.svg"
  install -Dm644 icons/48x48.png   "$pkgdir/usr/share/icons/hicolor/48x48/apps/$_appid.png"
  install -Dm644 icons/64x64.png   "$pkgdir/usr/share/icons/hicolor/64x64/apps/$_appid.png"
  install -Dm644 icons/128x128.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/$_appid.png"
  # legacy fallback for tools that only check pixmaps, not the hicolor theme
  install -Dm644 icons/128x128.png "$pkgdir/usr/share/pixmaps/$_appid.png"

  install -Dm644 orphycleaner.1 "$pkgdir/usr/share/man/man1/orphycleaner.1"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
