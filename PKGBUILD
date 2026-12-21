# Maintainer: Martin Fritz <Fritz.Martin99@web.de> 
pkgname=klassik
pkgver=1.0.1
pkgrel=2
pkgdesc="A modern recreation of the classic KDE 3 desktop experience for KDE Plasma 6."
arch=('x86_64')
url="https://github.com/neeeeow/Klassik"
license=('GPL')
depends=('qt6-base' 'qt6-declarative' 'kcoreaddons' 'kconfig' 'ki18n' 'kiconthemes' 'kxmlgui' 'kwidgetsaddons' 'knotifications' 'plasma-workspace' 'plasma-activities' 'kdecoration' 'plasma-desktop')
makedepends=('extra-cmake-modules' 'cmake')
optdepends=()
source=("https://github.com/neeeeow/Klassik/archive/refs/tags/v1.0.1.tar.gz")
sha256sums=("5aec77b5121e88fd3ef8f7c147ac370fee42b501d8ee22d9b6bb1e34068278d1")

build(){
    cd "$srcdir/Klassik-1.0.1"
    cmake -B build -DCMAKE_BUILD_TYPE=Release
    cmake --build build
}

package()
{
    DESTDIR="$pkgdir" cmake --install $srcdir/Klassik-1.0.1/build
}
