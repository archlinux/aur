# Maintainer: Berny23 <webmaster@berny23.de>
pkgname=virtual-surround-manager
pkgver=1.4.0
pkgrel=1
pkgdesc="3D sound for headphones"
arch=('x86_64' 'aarch64')
url="https://github.com/Berny23/virtual-surround-manager"
license=('MIT')
depends=('pipewire-audio'
    'libpipewire'
    'kirigami'
    'kirigami-addons'
    'ki18n'
    'kcoreaddons'
    'kconfig'
    'kiconthemes'
    'qqc2-desktop-style'
    'breeze'
    'qt6-base'
    'qt6-declarative')
makedepends=('cmake'
    'ninja'
    'extra-cmake-modules')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('28202c3b1405b43eac3067abd79be87621101dade7f4ffed8636da81ba7f5c92')

build() {
    cmake -B build -S "$pkgname-$pkgver" -G Ninja -DCMAKE_BUILD_TYPE=None
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
