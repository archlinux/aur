# Maintainer: Nico <d3sox at protonmail dot com>
# Contributor: Alejandro Valdes <alejandrovaldes@live.com>

pkgname=kwin-decoration-sierra-breeze-enhanced-git
_gitname=SierraBreezeEnhanced
pkgver=r260.4a4f085
pkgrel=2
pkgdesc="A fork of BreezeEnhanced to make it (arguably) more minimalistic and informative (git version)"
arch=('x86_64')
url="https://github.com/kupiqu/SierraBreezeEnhanced"
license=('GPL-3.0-or-later')
depends=('kwin' 'libstdc++')
makedepends=('git' 'cmake' 'extra-cmake-modules')
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_gitname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cmake -B build -S "$_gitname" -W no-dev \
    -D CMAKE_INSTALL_PREFIX=/usr \
    -D CMAKE_BUILD_TYPE=None \
    -D KDE_INSTALL_LIBDIR=lib \
    -D BUILD_TESTING=OFF \
    -D CMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -D KDE_INSTALL_USE_QT_SYS_PATHS=ON
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
