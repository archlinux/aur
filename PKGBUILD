# Maintainer: Marco von Rosenberg <codingmarco@gmail.com>
# Contributor: Luca Weiss <luca (at) z3ntu (dot) xyz>
# Contributor: FadeMind <fademind@gmail.com>
# Contributor: Frikilinux <frikilinux at gmail.com>
# Contributor: Artem Sereda <overmind88@gmail.com>

pkgname=kde-thumbnailer-hpgl-git
pkgver=2.0.0.r0.g3f7b596
pkgrel=1
pkgdesc='KDE / Dolphin thumbnails for HPGL (HP graphics language) files (git)'
arch=(i686 x86_64)
url=https://github.com/CodingMarco/kde-thumbnailer-hpgl
license=(GPL)
depends=(hp2xx kcoreaddons kio kio-extras qt6-base shared-mime-info)
makedepends=(git cmake extra-cmake-modules)
provides=("kde-thumbnailer-hpgl=${pkgver}")
conflicts=(kde-thumbnailer-hpgl)
source=(git+https://github.com/CodingMarco/kde-thumbnailer-hpgl.git)
md5sums=('SKIP')

pkgver() {
    cd "${pkgname%-git}"
    git describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cmake -S "${pkgname%-git}" -B build \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DKDE_INSTALL_USE_QT_SYS_PATHS=ON
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
