# Maintainer: Timothy Palpant <tim@palpant.us>

pkgname=ktodo
pkgver=1.4.2
pkgrel=1
pkgdesc='Native Todoist client built with Qt 6 and Kirigami'
arch=('x86_64' 'aarch64')
url='https://github.com/timpalpant/ktodo'
license=('GPL-3.0-or-later')

depends=(
  'glibc'
  'libgcc'
  'libstdc++'
  'qt6-base'
  'qt6-declarative'
  'qt6-networkauth'
  'kirigami'
  'kirigami-addons'
  'ki18n'
  'kconfig'
  'kcoreaddons'
  'knotifications'
  'kwallet'
  'kiconthemes'
  'kwindowsystem'
  'hicolor-icon-theme'
  # Provides the "org.kde.desktop" QQC2 style main.cpp always selects
  # (QQuickStyle::setStyle(), guarded only by QT_QUICK_CONTROLS_STYLE not
  # already being set). Neither kirigami nor kirigami-addons pulls this in on
  # Arch, so it must be a hard depends here, not optdepends: without it the
  # QML engine refuses to load at all. Confirmed by building and running this
  # package in a bare archlinux container: `module "org.kde.desktop" is not
  # installed`.
  'qqc2-desktop-style'
)

makedepends=('cmake' 'ninja' 'qt6-tools')

# The release asset built by .github/workflows/release.yml, not the archive
# GitHub generates on demand: the uploaded file is immutable and its digest is
# published alongside it, so there is a fixed value to check against.
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
# Never SKIP here. This is a fixed tarball, not a VCS checkout, so SKIP would
# mean makepkg builds whatever the download happened to return. Take the value
# from ktodo-$pkgver.tar.gz.sha256 in the release; the release workflow prints
# the line to paste. An unreplaced placeholder fails the build, which is the
# point -- a wrong hash must stop the build, not be waved through.
sha256sums=('2307d296fb7b4310cc53fc8e22567706bc05393cc6d89d10c9624d50ddd7ed15')

# Todoist OAuth client registered for this package. A desktop application is a
# "public client" under RFC 8252: anything shipped in the binary can be
# extracted, so this pair identifies the build rather than authenticating it.
# Users who prefer their own registration can override both at runtime in
# ~/.config/ktodorc without rebuilding.
_oauth_client_id='d4301c1cbb8a4fba89707b3b0d7040b5'
_oauth_client_secret='6d6c0f6ae46140eeb873fb14cf8e8064'

build() {
  cmake -B build -S "$pkgname-$pkgver" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=ON \
    -DKTODO_OAUTH_CLIENT_ID="$_oauth_client_id" \
    -DKTODO_OAUTH_CLIENT_SECRET="$_oauth_client_secret"
  cmake --build build
}

check() {
  # Headless, and touches neither the network nor a Todoist account.
  ctest --test-dir build --output-on-failure --no-tests=error
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
