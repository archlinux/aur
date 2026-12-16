# Maintainer: muttleyxd <mateusz [at] szychowski.it>
_gittag=commit-468
pkgname=arma3-unix-launcher-bin
pkgver=468.8acc2fd
pkgrel=1
pkgdesc="Launcher for ArmA 3 on Linux and Mac OS X (with Steamworks SDK)"
arch=('x86_64')
url="https://github.com/muttleyxd/arma3-unix-launcher"
license=('MIT')
depends=('fmt' 'pugixml' 'qt6-base' 'qt6-svg' 'spdlog')
provides=('arma3-unix-launcher')
conflicts=('arma3-unix-launcher')
source=("https://github.com/muttleyxd/arma3-unix-launcher/releases/download/$_gittag/arma3-unix-launcher-$pkgver-$pkgrel-x86_64.pkg.tar.zst")
sha256sums=('bc51a814bbe2a9116d24be463481552d59f1f07f910d79434c6c4a36788e68fb')

package() 
{
    cp -r "$srcdir/usr" "$pkgdir/usr"
}
