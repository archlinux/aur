# Maintainer: Alex Indigo <iam@alexindigo.com>

pkgname=iput-cli
pkgver=0.1.20
pkgrel=1
pkgdesc='iPod sync tool for music and music videos (CLI and daemon only)'
arch=('x86_64')
url='https://github.com/atmosphera-dev/iput'
license=('GPL-3.0-or-later')
depends=('qt6-base>=6.8' 'libgpod' 'taglib>=2.0' 'sqlite' 'ffmpeg' 'glib2' 'udisks2')
makedepends=('cmake>=3.28' 'ninja' 'cppcheck')
checkdepends=('git')
provides=('iput-cli')
conflicts=('iput' 'iput-bin' 'iput-git' 'iput-cli-bin' 'iput-cli-git')
options=('!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('dd08a1ef60d23b8a20428c0652c49e9033386513f5ef7fd388ea530f640ab142')

build() {
    cd "$srcdir"
    cmake -S "${srcdir}/iput-${pkgver}" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release -DCMAKE_SKIP_RPATH=ON \
        -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib \
        -DCMAKE_INSTALL_DATADIR=share -DBUILD_TESTING=ON -DIPUT_BUILD_APP=OFF
    cmake --build build
}

check() {
    cd "$srcdir"
    QT_QPA_PLATFORM=offscreen ctest --test-dir build --output-on-failure -LE real-device
}

package() {
    cd "$srcdir"
    DESTDIR="$pkgdir" cmake --install build
}
