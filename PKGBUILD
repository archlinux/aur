# Maintainer: LabyStudio
# Published to the AUR by .github/workflows/release.yml; @...@ are filled in there.
pkgname=plumb
pkgver=1.0.0
pkgrel=1
pkgdesc="Plasma system tray applet to route audio between apps and devices (PipeWire)"
arch=('x86_64')
url="https://github.com/LabyStudio/plumb"
license=('MIT')
depends=('plasma-workspace' 'libplasma' 'kservice' 'kcoreaddons' 'kiconthemes' 'pipewire' 'qt6-declarative' 'kirigami')
makedepends=('cmake' 'extra-cmake-modules' 'ninja' 'plasma-wayland-protocols' 'qt6-wayland' 'wayland')
source=("plumb-${pkgver}.tar.gz::https://github.com/LabyStudio/plumb/releases/download/v${pkgver}/plumb-${pkgver}.tar.gz")
sha256sums=('88f3428fd55d5658e8c9d3255c13556bd2762a30d70dab537c8384deb528e826')

build() {
    cmake -S "plumb-${pkgver}" -B build -G Ninja -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "plumb-${pkgver}/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
