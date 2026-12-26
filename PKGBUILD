# Maintainer: Alex Indigo <ai@aegis.one>

pkgname=vostop
pkgver=0.1.0
pkgrel=1
pkgdesc='System monitor and process manager with customizable QML widgets'
arch=('x86_64' 'aarch64')
url='https://github.com/alexindigo/vostop'
license=('GPL-3.0-only')
depends=('glibc' 'libgcc' 'libstdc++' 'qt6-base>=6.10' 'qt6-declarative>=6.10' 'qt6-topqml>=0.3.0')
makedepends=('cmake')
conflicts=('vostop-git' 'vostop-bin')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'vostop.desktop')
sha256sums=('2b496d38899e18f48fd45e007e01ecd3cfd208a7f58e30ace365c230a01757ac'
            '0c0f0ad4e3b195f3173e3226ad531f83f538b4fe45fd621ab301760d0cacfc69')

build() {
    cmake -S "$pkgname-$pkgver" -B build \
        -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_SKIP_RPATH=ON -DBUILD_TESTING=OFF
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 vostop.desktop "$pkgdir/usr/share/applications/vostop.desktop"
}
