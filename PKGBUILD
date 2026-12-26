# Maintainer: Jason Scurtu <code@xarbit.dev>
# Contributor: HurricanePootis <hurricanepootis@protonmail.com>
#
# Development AUR package — builds the latest `main`. CI renders 2.0.0.r1787.g02b3489b
# with the current VCS version (base.r<count>.g<sha>) so the AUR page
# shows a live version; pkgver() recomputes it at build time. CI keeps
# this in sync — edit this template, not the AUR repo.
pkgname=plasma6-applets-appgrid-git
pkgver=2.0.0.r1787.g02b3489b
pkgrel=1
pkgdesc="An application launcher for KDE Plasma that you arrange yourself (development build source)"
arch=('x86_64')
url="https://appgrid.xarbit.dev"
license=('GPL-2.0-or-later' 'CC0-1.0') # the icons are CC0 (REUSE.toml); both are Arch common licenses
provides=('plasma6-applets-appgrid')
conflicts=('plasma6-applets-appgrid')
install='plasma6-applets-appgrid.install'
depends=(
    'plasma-workspace>=6.8'
    'libplasma>=6.8'
    'qt6-base'
    'qt6-declarative'
    'layer-shell-qt'
    'kservice'
    'ki18n'
    'kio'
    'krunner'
    'kirigami'
    'kiconthemes'
    'kdeclarative'
    'kcoreaddons'
    'kconfig'
    'kwindowsystem'
    'kcmutils'
    'plasma-activities'
    'plasma-activities-stats'
    'appstream-qt'
    'hicolor-icon-theme'
    'glibc'
    'libstdc++'
)
makedepends=(
    'cmake'
    'extra-cmake-modules'
    'git'
    'gettext'
)
source=("plasma6-applet-appgrid::git+https://github.com/xarbit/plasma6-applet-appgrid.git#branch=main")
sha256sums=('SKIP')

pkgver() {
    cd "plasma6-applet-appgrid"
    local base
    base=$(sh scripts/version.sh .)
    printf '%s.r%s.g%s' "$base" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cmake -B build -S "plasma6-applet-appgrid" \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
