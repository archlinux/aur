# Maintainer: Tim Palpant <tim@palpant.us>

pkgname=knord
pkgver=0.1.4
pkgrel=1
pkgdesc="Native Kirigami front end for NordVPN"
arch=('x86_64' 'aarch64')
url="https://github.com/timpalpant/knord"
license=('GPL-3.0-or-later')
depends=(
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libstdc++'
  'qt6-base'
  'qt6-declarative'
  'kirigami'
  'kirigami-addons'
  'ki18n'
  'kcoreaddons'
  'kconfig'
  'knotifications'
  'kiconthemes'
  'kstatusnotifieritem'
  'kwindowsystem'
  # KNord is a front end for this client and does nothing without it. Depend on
  # the virtual name rather than nordvpn-bin, so any package providing the CLI
  # satisfies it.
  'nordvpn'
  # Not optional: main.cpp selects the "org.kde.desktop" QQC2 style, and
  # without this package providing it the QML engine refuses to load at all
  # ("module \"org.kde.desktop\" is not installed"), confirmed by installing
  # a bare .deb/.rpm build of knord in a fresh container with none of
  # Plasma's own dependencies pre-satisfied and forcing that style via
  # QT_QUICK_CONTROLS_STYLE. Not a look-and-feel nicety outside Plasma.
  'qqc2-desktop-style'
)
makedepends=('cmake' 'ninja')
# Note: extra-cmake-modules is deliberately not required; each KF6 component is
# located with its own find_package.
# The release asset built by .github/workflows/release.yml, not the archive
# GitHub generates on demand: the uploaded file is immutable and its digest is
# published alongside it, so there is a fixed value to check against.
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
# Never SKIP here. This is a fixed tarball, not a VCS checkout, so SKIP would
# mean makepkg builds whatever the download happened to return. Take the value
# from knord-$pkgver.tar.gz.sha256 in the release; the release workflow prints
# the line to paste. An unreplaced placeholder fails the build, which is the
# point -- a wrong hash must stop the build, not be waved through.
sha256sums=('7bc28f20f850a37ca820b03cd6ea100eed84b60b4ff47991ce5462f11b1b201a')

build() {
  cmake -B build -S "$pkgname-$pkgver" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=ON
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure --no-tests=error
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
