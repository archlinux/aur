# Maintainer: Alex Indigo <iam@alexindigo.com>

pkgname=iput
pkgver=0.1.1
pkgrel=1
pkgdesc='iPod sync tool for music and music videos'
arch=('x86_64')
url='https://github.com/atmosphera-dev/iput'
license=('GPL-3.0-or-later')
depends=('qt6-base>=6.8' 'qt6-declarative>=6.8' 'qt6-dbusqml>=1.1.2' 'qt6-svg' 'libgpod' 'taglib>=2.0' 'sqlite' 'ffmpeg' 'glib2' 'udisks2')
makedepends=('cmake>=3.28' 'ninja' 'qt6-tools')
conflicts=('iput-git' 'iput-bin')
options=('!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('71445b79f38a8116efc092bd4ab8124b725ad68676bf14ff45d2554af6ddc93e')

build() {
    cd "$srcdir"
    cmake -S "${srcdir}/iput-${pkgver}" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release -DCMAKE_SKIP_RPATH=ON \
        -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib \
        -DCMAKE_INSTALL_DATADIR=share -DBUILD_TESTING=ON
    cmake --build build
}

check() {
    cd "$srcdir"
    QT_QPA_PLATFORM=offscreen ctest --test-dir build --output-on-failure
}

package() {
    cd "$srcdir"
    DESTDIR="$pkgdir" cmake --install build
}
