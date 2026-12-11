# Maintainer: tak0dan
pkgname=sunshine4
pkgver=1.0.2
pkgrel=1
pkgdesc="Addons for end-4's dotfiles; the Sunshine Desktop addon turns Hyprland into a desktop with a grid, widgets and a taskbar"
arch=('any')
url="https://github.com/tak0dan/sunshine4"
license=('GPL-3.0-or-later')
depends=('python' 'quickshell')
optdepends=('hyprland: autostart and stacking above the wallpaper' 'illogical-impulse: launcher and wallpaper picker integration')
makedepends=('git')
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

package() {
  cd "$pkgname"
  install -dm755 "$pkgdir/usr/share/sunshine4" "$pkgdir/usr/bin"
  cp -r core addons bin "$pkgdir/usr/share/sunshine4/"
  chmod -R u=rwX,go=rX "$pkgdir/usr/share/sunshine4"
  chmod 755 "$pkgdir/usr/share/sunshine4/bin/sunshine4"
  ln -s ../share/sunshine4/bin/sunshine4 "$pkgdir/usr/bin/sunshine4"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
