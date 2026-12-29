# Maintainer: NasirA1991 <evilleader91@gmail.com>

pkgname=steam-library-mover-bin
# Pin a published binary. The release workflow updates the version and checksum together.
pkgver=0.3.0
pkgrel=1
pkgdesc="Move installed Steam games between Steam libraries safely (prebuilt)"
arch=('x86_64')
url="https://github.com/NasirA1991/steam-library-mover"
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-svg' 'hicolor-icon-theme')
optdepends=('steam: native Steam client' 'flatpak: Flatpak Steam client')
provides=("steam-library-mover=$pkgver")
conflicts=('steam-library-mover')
options=('!debug')
source=("steam-library-mover-$pkgver-1-x86_64.pkg.tar.zst::https://github.com/NasirA1991/steam-library-mover/releases/download/v$pkgver/steam-library-mover-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('7d2dbe3c5fc3c28e401589cbda061203651b43e7ec2d92570d6cd5d0b94d2406')
noextract=("steam-library-mover-$pkgver-1-x86_64.pkg.tar.zst")

package() {
    bsdtar -xf "$srcdir/steam-library-mover-$pkgver-1-x86_64.pkg.tar.zst" -C "$pkgdir" usr/
}
