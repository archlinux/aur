# Maintainer: muttleyxd <mateusz [at] szychowski.it>
_gittag=commit-465
pkgname=arma3-unix-launcher-bin
pkgver=465.a43ad2f
pkgrel=1
pkgdesc="Launcher for ArmA 3 on Linux and Mac OS X (with Steamworks SDK)"
arch=('x86_64')
url="https://github.com/muttleyxd/arma3-unix-launcher"
license=('MIT')
depends=('fmt' 'pugixml' 'qt6-base' 'qt6-svg' 'spdlog')
provides=('arma3-unix-launcher')
conflicts=('arma3-unix-launcher')
source=("https://github.com/muttleyxd/arma3-unix-launcher/releases/download/$_gittag/arma3-unix-launcher-$pkgver-$pkgrel-x86_64.pkg.tar.zst")
sha256sums=('c085dce25006730af9c5148dc3a765bab10ad433c114a16e9c239ebfe2f4fe81')

package() 
{
    cp -r "$srcdir/usr" "$pkgdir/usr"
}
