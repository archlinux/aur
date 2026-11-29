# SPDX-FileCopyrightText: 2026 Strandzen <strandzen@gmail.com>
# SPDX-License-Identifier: GPL-2.0-or-later

# Maintainer: Strandzen <strandzen@gmail.com>
#
# Stable release build. For the latest commit, use packaging/sirkel-git/PKGBUILD.
# On a new release, update pkgver and the checksum
# (updpkgsums).
pkgname=sirkel
pkgver=0.6.2
pkgrel=1
pkgdesc="Loop-inspired directional window snapping for KDE Plasma (KWin effect)"
arch=('x86_64' 'aarch64')
url="https://github.com/strandzen/Sirkel"
license=('GPL-2.0-or-later')
depends=('kwin' 'qt6-base' 'qt6-declarative' 'hicolor-icon-theme' 'kconfig' 'kcolorscheme' 'kcoreaddons'
         'kglobalaccel' 'ki18n' 'kcmutils' 'kwindowsystem' 'kirigami' 'kdeclarative'
         'knotifications' 'kio' 'kservice')
makedepends=('cmake' 'extra-cmake-modules' 'vulkan-headers')
optdepends=('keyd: use Caps Lock as the trigger (otherwise pick a key combination in the settings)')
conflicts=('sirkel-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "sirkel-rebuild.hook")
sha256sums=('effc51e2489680881b88d4405737ede122b3616f9b448746f85a460d37bbb1a6'
            '4cfc276d376b22ff762c9b6a8ae2000a3aeec879b88265747437638bfd2ebb12')

build() {
  # Always from scratch: a KWin update installs headers older than the
  # objects left from the last build, so make would keep the old KWin's IID.
  rm -rf build
  cmake -B build -S "Sirkel-$pkgver" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=ON
  cmake --build build
}

check() {
  QT_QPA_PLATFORM=offscreen ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  # KWin only loads effects built for its exact version: remind to rebuild.
  install -Dm644 sirkel-rebuild.hook "$pkgdir/usr/share/libalpm/hooks/sirkel-rebuild.hook"
  # Which AUR package this is, for sirkel-rebuild's Rebuild button: it
  # downloads that package's current snapshot from the AUR and builds it.
  printf '%s\n' "$pkgname" | install -Dm644 /dev/stdin "$pkgdir/usr/share/sirkel/rebuild/aur-package"
}
