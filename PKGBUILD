# Maintainer: LabyStudio
# Published to the AUR by .github/workflows/release.yml; @...@ are filled in there.
pkgname=plumb
pkgver=1.0.1
pkgrel=1
pkgdesc="Plasma system tray applet to route audio between apps and devices (PipeWire)"
arch=('x86_64')
url="https://github.com/LabyStudio/plumb"
license=('MIT')
depends=('plasma-workspace' 'libplasma' 'kservice' 'kcoreaddons' 'kiconthemes' 'pipewire' 'qt6-declarative' 'kirigami')
makedepends=('cmake' 'extra-cmake-modules' 'ninja' 'plasma-wayland-protocols' 'qt6-wayland' 'wayland')
source=("plumb-${pkgver}.tar.gz::https://github.com/LabyStudio/plumb/releases/download/v${pkgver}/plumb-${pkgver}.tar.gz")
sha256sums=('e18938e098a2f294c7c2c555f99d940512923e802a24003fe1fe37c7a6f855d3')

build() {
    cmake -S "plumb-${pkgver}" -B build -G Ninja -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "plumb-${pkgver}/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
