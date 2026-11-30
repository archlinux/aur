# Maintainer: gaou-piou <i.am.piou@gmail.com>
pkgname=gnome-shell-extension-squircle-corners
_uuid=squircle-corners@gaou-piou
pkgver=1
pkgrel=1
pkgdesc="Squircle window corners with a shadow in the same shape for every app, compatible with wobbly windows"
arch=('any')
url="https://github.com/gaou-piou/squircle-corners"
license=('GPL-3.0-or-later')
depends=('gnome-shell>=1:51' 'gnome-shell<1:52')
makedepends=('git')
source=("squircle-corners::git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

package() {
  cd squircle-corners
  local dest="$pkgdir/usr/share/gnome-shell/extensions/$_uuid"
  install -Dm644 -t "$dest" "$_uuid"/{extension.js,prefs.js,metadata.json}
  # the schema system-wide: glib2's pacman hook compiles it
  install -Dm644 -t "$pkgdir/usr/share/glib-2.0/schemas" \
    "$_uuid"/schemas/org.gnome.shell.extensions.squircle-corners.gschema.xml
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
