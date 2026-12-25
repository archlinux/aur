# Maintainer: Hamza Abdelmoumene <250554870+hamza-abdelmoumene@users.noreply.github.com>
pkgname=vespera
pkgver=0.3.0
pkgrel=1
pkgdesc="Standalone music player companion: karaoke lyrics, album-coloured themes, visualizer and equalizer"
arch=('x86_64' 'aarch64')
url="https://github.com/hamza-abdelmoumene/vespera"
license=('MIT')
depends=('gcc-libs' 'glibc' 'hicolor-icon-theme' 'qt6-base' 'qt6-declarative')
makedepends=('cmake' 'ninja')
optdepends=('cava: audio visualizer'
            'easyeffects: 10-band equalizer')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# Update with: makepkg -g   (or updpkgsums) after the tag is published.
sha256sums=('9a6048037a416c04b3311b198c3cf77a824866f28e1ee6aa730174aeb2c80a53')

build() {
    cmake -S "$pkgname-$pkgver" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "$pkgname-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
