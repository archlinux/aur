# Maintainer: Filippo Veneri <filippo.veneri@gmail.com>

# Builds the tagged release from source. The PKGBUILD in the project's own
# pkgbuild/ folder is a different thing: it packages a local checkout for
# `bin/install` and never downloads anything.
#
# To release: set pkgver, run `updpkgsums`, regenerate .SRCINFO with
# `makepkg --printsrcinfo > .SRCINFO`, and push both.

pkgname=scanned
pkgver=0.2.0
pkgrel=1
pkgdesc="Keyboard-first document scanner for Omarchy, from SANE scanner to PDF"
arch=('x86_64' 'aarch64')
url="https://github.com/alchemy/scanned"
license=('MIT')
depends=(
  'qt6-base'          # also QtDBus (portal) and QtConcurrent (PDF export)
  'qt6-declarative'   # Qt Quick, Material style, QtQuick.Shapes
  'qt6-svg'           # the window and launcher icon
  'qt6-wayland'
  'xdg-desktop-portal' # the save dialog
  'sane'              # scanimage, which scanned runs for every scan
  'sane-airscan'      # driverless eSCL/WSD network scanners
)
conflicts=('omascan')
replaces=('omascan')
optdepends=('ipp-usb: driverless scanners connected over USB')
makedepends=('gcc' 'make')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('e889235d5424e79e95c14cbb4d58fc54ed496d546a8431cabe8f1eea2329da14')

build() {
  mkdir -p build
  cd build
  qmake6 "../${pkgname}-${pkgver}/scanned.pro"
  make
}

check() {
  mkdir -p tests
  cd tests
  qmake6 "../${pkgname}-${pkgver}/tests/scanned_tests.pro"
  make
  QT_QPA_PLATFORM=offscreen ./scanned_tests
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 ../build/scanned "${pkgdir}/usr/bin/scanned"
  install -Dm644 pkgbuild/scanned.desktop "${pkgdir}/usr/share/applications/scanned.desktop"
  install -Dm644 pkgbuild/scanned.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/scanned.svg"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
