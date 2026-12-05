# Maintainer: Alex Indigo <ai@aegis.one>

pkgname=qt6-imvqml
pkgver=0.1.8
pkgrel=1
pkgdesc='Qt Quick image pipeline with an isolated decoder'
arch=('x86_64')
url='https://github.com/alexindigo/imvqml'
license=('LGPL-3.0-only')
depends=('glib2' 'glibc' 'libgcc' 'libstdc++' 'libvips' 'libwebp' 'qt6-base' 'qt6-declarative' 'qt6-imageformats' 'kimageformats')
makedepends=('cmake' 'mpv' 'ninja')
optdepends=('mpv: optional video frame capture')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('bae60bd85cbcbe01923465f7329e69e724166d601bc342febae99874822a0faf')

build() {
    cmake -S "imvqml-$pkgver" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DCMAKE_INSTALL_LIBEXECDIR=lib/imvqml \
        -DBUILD_TESTING=OFF \
        -DIMV_ENABLE_VIDEO=ON
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
