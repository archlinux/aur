# Maintainer: SkyfaR
pkgname=unglorious-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Settings for the GMMK PRO keyboard: lighting, keys, macros and profiles'
arch=(x86_64)
url='https://github.com/DrSkyfaR/unglorious'
license=('GPL-3.0-or-later AND OFL-1.1 AND MIT')
depends=(glibc hicolor-icon-theme libgcc libstdc++ 'qt6-base>=6.12' 'qt6-declarative>=6.12' qt6-svg)
optdepends=('xdg-desktop-portal: file dialogs of the desktop')
provides=("unglorious=$pkgver")
conflicts=(unglorious)
# Already stripped, so there is nothing for a debug package.
options=(!strip !debug)
source=("$url/releases/download/v$pkgver/unglorious-$pkgver-x86_64.tar.zst")
sha256sums=('8315466e58a35045911dc89925395b605aa0a747c4ed0159ba036fcff29a8414')

package() {
    cp -r usr "$pkgdir/"
    mv "$pkgdir/usr/share/licenses/unglorious" "$pkgdir/usr/share/licenses/$pkgname"
}
