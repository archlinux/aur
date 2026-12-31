# Maintainer: willy059 <55950214+willy059@users.noreply.github.com>

pkgname=gnome-shell-extension-removable-media-activity
pkgver=1.1
pkgrel=1
pkgdesc="One top bar icon per USB drive or SD card, with read/write activity, speeds and eject"
arch=('any')
url="https://github.com/willy059/gnome-shell-extension-removable-media-activity"
license=('GPL-2.0-or-later')
depends=('gnome-shell>=1:51' 'gvfs' 'udisks2')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('52e7ab11d0d65799b9ffc4c2748d8410ad5f777ffed9dd6e13407f0626c71599')

_uuid=removable-media-activity@willy059.github.io

build() {
  cd "$pkgname-$pkgver"
  local po
  for po in po/*.po; do
    msgfmt -o "${po%.po}.mo" "$po"
  done
}

package() {
  cd "$pkgname-$pkgver"
  local dest="$pkgdir/usr/share/gnome-shell/extensions/$_uuid" mo
  install -d "$dest/icons"
  install -m644 src/*.js src/metadata.json src/stylesheet.css "$dest/"
  install -m644 src/icons/*.svg "$dest/icons/"
  for mo in po/*.mo; do
    install -Dm644 "$mo" "$pkgdir/usr/share/locale/$(basename "$mo" .mo)/LC_MESSAGES/$_uuid.mo"
  done
}
