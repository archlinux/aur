# Maintainer: Beni Reber <archlinux@br-media.ch>
pkgname=tslens
pkgver=0.9
pkgrel=1
pkgdesc="MPEG transport stream (DVB) analyzer: TR 101 290, bitrates, PSI/SI, PCR, teletext, DAB, SRT, RIST"
arch=(x86_64)
url="https://github.com/br-online/tslens"
license=(GPL-3.0-or-later)
depends=(faad2 ffmpeg glibc hicolor-icon-theme libdvbcsa libgcc librist libstdc++ qt6-base qt6-multimedia qt6-translations srt)
makedepends=(cmake ninja qt6-tools)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7ae25df9887b37a96020e0d6189b9f243931bfac7c30551e577f93d4c7364255')

build() {
    cmake -S "$pkgname-$pkgver" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DTSLENS_I18N=ON \
        -DTSLENS_BISS=ON
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
