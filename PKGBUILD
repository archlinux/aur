# Maintainer: Jason Scurtu <code@xarbit.dev>
# Contributor: HurricanePootis <hurricanepootis@protonmail.com>
#
# Development AUR package — builds the latest `main`. CI renders 2.0.0.r1070.g618d968
# with the current VCS version (base.r<count>.g<sha>) so the AUR page
# shows a live version; pkgver() recomputes it at build time. CI keeps
# this in sync — edit this template, not the AUR repo.
pkgname=plasma6-applets-appgrid-git
pkgver=2.0.0.r1070.g618d968
pkgrel=1
pkgdesc="A modern application launcher for KDE Plasma (development build)"
arch=('x86_64')
url="https://appgrid.xarbit.dev"
license=('GPL-2.0-or-later')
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
    'ksvg'
    'kdeclarative'
    'kcoreaddons'
    'kcolorscheme'
    'kconfig'
    'kcompletion'
    'kjobwidgets'
    'kwidgetsaddons'
    'kwindowsystem'
    'kcmutils'
    'plasma-activities'
    'plasma-activities-stats'
    'appstream-qt'
    'libx11'
    'libglvnd'
    'glibc'
    'libgcc'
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
    base=$(grep -oP 'project\(AppGrid VERSION \K[0-9.]+' CMakeLists.txt)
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
