# Maintainer: alba4k <blaskoazzolaaaron[at]gmail.com>

_pkgname="hyprscreenshot"
pkgname="$_pkgname-git"
pkgver=0.0.1
pkgrel=1
pkgdesc="A hyprtoolkit-based screenshot utility"
arch=('x86_64' 'aarch64')
url="https://github.com/hyprwm/hyprscreenshot"
license=('BSD-3-Clause')

depends=(
  cairo
  hyprtoolkit-git
  hyprutils-git
  libdrm
  libpng
  libxkbcommon
  pixman
)
makedepends=(
  cmake
  git
  ninja
)

provides=("$_pkgname=${pkgver%%.r*}")
conflicts=("$_pkgname")

_pkgsrc=$_pkgname
source=("$_pkgsrc::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgsrc"
  set -o pipefail                            # CHANGE THIS ONCE A TAGGED RELEASE COMES OUT
  if git describe; then
    local _tag=$(git tag -l --contains $(git describe --tags --abbrev=0) --sort=-v:refname | head -n1 | sed 's/^v//')
    printf "%s.r%s.g%s" "$_tag" $(git rev-list --count --cherry-pick "v${_tag}...HEAD") $(git rev-parse --short=7 HEAD)
  else
    echo 0.0.1
  fi
}

build() {
  local cmake_options=(
    -B build
    -S "$_pkgsrc"
    -G Ninja
    -W no-dev
    -D CMAKE_BUILD_TYPE=None
    -D CMAKE_INSTALL_PREFIX=/usr
  )
  cmake "${cmake_options[@]}"
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$_pkgsrc/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}

