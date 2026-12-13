# Maintainer: tiziodcaio <dbas dot so at poul dot org>
# Contributor: Dariusz Pelowski <dariusz pelowski gmail com>

pkgname=opkg
pkgver=0.10.0
pkgrel=1
pkgdesc="Opkg is a lightweight package management system based upon ipkg"
arch=('i386' 'x86_64')
url="https://git.yoctoproject.org/opkg"
license=('GPL')
depends=('curl' 'libarchive' 'gpgme' 'libsolv>=0.7.14' 'zstd')
source=("git+https://git.yoctoproject.org/opkg#tag=v${pkgver}")
sha256sums=('9b81beb20b2e9eff807aee7ca22752addaf73a21947811a4574e8ffc65f2b814')

build() {
    local cmake_options=(
    -B build
    -S $pkgname
    -W no-author
    -D CMAKE_BUILD_TYPE=None
    -D CMAKE_INSTALL_PREFIX=/usr
    )
    cmake "${cmake_options[@]}"
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
