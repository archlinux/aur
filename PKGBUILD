pkgname=fenriz-maintenance-git
pkgver=0.2.0
pkgrel=1
pkgdesc="System updates and maintenance for Arch Linux"
arch=('x86_64')
url="https://github.com/zackb/fenriz"
license=('MIT')
depends=('gtk4' 'glib2' 'json-glib' 'libsoup3' 'pacman' 'flatpak' 'fwupd' 'polkit')
makedepends=('cmake' 'ninja' 'git')
optdepends=('git: AUR updates'
            'base-devel: AUR updates'
            'pacman-contrib: merge config files'
            'sudo: merge config files'
            'fenriz-bar: indicator on the bar')
provides=('fenriz-maintenance')
conflicts=('fenriz-maintenance' 'fenriz-maintenance-bin')
source=("git+${url}.git")
sha256sums=('SKIP')

# the git source dir is named after the repo, not the package
pkgver() {
    cd fenriz
    git describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//'
}

# maintenance compiles sources from ../desktop, so it builds from the full checkout
build() {
    cmake -B build -S fenriz/maintenance -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
