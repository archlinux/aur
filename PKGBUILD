# Maintainer: Nícolas F. R. A. Prado <n at nfraprado dot net>
pkgname=gnome-shell-extension-focus-changer-git
_uuid=focus-changer@heartmire
pkgver=26.r48.g6c82d26
pkgrel=1
pkgdesc="GNOME shell extension to change focus between windows in all directions using your keyboard"
arch=('any')
url="https://github.com/martinhjartmyr/gnome-shell-extension-focus-changer"
license=('GPL-2.0-or-later')
depends=('gnome-shell')
makedepends=('git')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd $pkgname
  local _ver
  _ver=$(grep -oP '"version":\s*\K[0-9]+' metadata.json)
  printf "%s.r%s.g%s" "$_ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd $pkgname
  gnome-extensions pack
}

package() {
  cd $pkgname
  install -dm755 "$pkgdir/usr/share/gnome-shell/extensions/$_uuid"
  bsdtar -xf "$_uuid.shell-extension.zip" -C "$pkgdir/usr/share/gnome-shell/extensions/$_uuid/" --no-same-owner
  install -dm755 "$pkgdir/usr/share/glib-2.0"
  mv "$pkgdir"/usr/share/gnome-shell/extensions/*/schemas "$pkgdir/usr/share/glib-2.0"
  mv "$pkgdir"/usr/share/gnome-shell/extensions/*/locale "$pkgdir/usr/share"
}
