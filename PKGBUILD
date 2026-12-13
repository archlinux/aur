# Maintainer: LabyStudio
# Published to the AUR by .github/workflows/release.yml; @...@ are filled in there.
pkgname=plumb
pkgver=1.0.2
pkgrel=1
pkgdesc="Plasma system tray applet to route audio between apps and devices (PipeWire)"
arch=('x86_64')
url="https://github.com/LabyStudio/plumb"
license=('MIT')
depends=('plasma-workspace' 'libplasma' 'kservice' 'kcoreaddons' 'kiconthemes' 'pipewire' 'qt6-declarative' 'kirigami')
makedepends=('cmake' 'extra-cmake-modules' 'ninja' 'plasma-wayland-protocols' 'qt6-wayland' 'wayland')
source=("plumb-${pkgver}.tar.gz::https://github.com/LabyStudio/plumb/releases/download/v${pkgver}/plumb-${pkgver}.tar.gz")
sha256sums=('5c69d1ac3ed4de6eb5d415eea98826d32d301539f9bcf89766a6586258624b27')

build() {
    cmake -S "plumb-${pkgver}" -B build -G Ninja -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "plumb-${pkgver}/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
