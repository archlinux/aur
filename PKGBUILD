# Maintainer: LogicalKarma

pkgname=snowhush-bin
_pkgname=snowhush
pkgver=0.14.0
pkgrel=1
pkgdesc="Snow on your Wayland desktop, in KDE Plasma, Hyprland, Sway or niri: it settles on windows and parts around the cursor (prebuilt)"
arch=('x86_64')
url="https://github.com/mbezruchko/Snowhush"
license=('PolyForm-Noncommercial-1.0.0')
depends=('libglvnd' 'wayland' 'libffi' 'libgcc' 'glibc' 'hicolor-icon-theme')
provides=("$_pkgname")
conflicts=("$_pkgname" "$_pkgname-git")
options=('!strip' '!debug')
source=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-linux-x86_64.tar.gz")
sha256sums=('13da65f3dbfc6f0b21c47aeef544749a93c574dbeef991e893946e3945fe76b7')

package() {
  cp -a usr "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/$_pkgname" "$pkgdir/usr/share/licenses/$pkgname"
}
