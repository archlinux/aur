# Maintainer: LabyStudio
# Published to the AUR by .github/workflows/release.yml; @...@ are filled in there.
pkgname=kapture
pkgver=0.1.0
pkgrel=1
pkgdesc="Fast screenshots and screen recordings for KDE Plasma (Wayland)"
arch=('x86_64')
url="https://github.com/LabyStudio/kapture"
license=('MIT')
depends=('qt6-base' 'qt6-declarative' 'qt6-wayland' 'kwin' 'kglobalaccel' 'knotifications' 'ki18n' 'kirigami' 'kirigami-addons'
         'qqc2-desktop-style' 'layer-shell-qt' 'kwayland' 'kpipewire' 'pipewire')
optdepends=('libva-mesa-driver: hardware video encoding on AMD'
            'intel-media-driver: hardware video encoding on Intel')
makedepends=('cmake' 'extra-cmake-modules' 'ninja' 'plasma-wayland-protocols')
source=("kapture-${pkgver}.tar.gz::https://github.com/LabyStudio/kapture/releases/download/v${pkgver}/kapture-${pkgver}.tar.gz")
sha256sums=('b1b50c6cf67488260161f44d13dfe7bd1caed7c590306f5dd6f0bc8e86745588')

build() {
    cmake -S "kapture-${pkgver}" -B build -G Ninja -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "kapture-${pkgver}/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
