# Maintainer: Misaka 19465 <19465@misakanet.team>

_pkgname=fcitx5-virtualkeyboard-ui
pkgname=$_pkgname-git
pkgver=5.1.1.r70.g3cb6579
pkgrel=1
pkgdesc='Wayland virtual keyboard UI module for Fcitx5'
arch=('x86_64')
url='https://github.com/clear-code/fcitx5-virtualkeyboard-ui'
license=('LGPL-2.1-or-later')
depends=(
  'cairo'
  'fcitx5>=5.1.6'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'libgcc'
  'libstdc++'
  'pango'
  'wayland'
)
makedepends=(
  'cmake'
  'extra-cmake-modules'
  'fmt'
  'git'
  'ninja'
  'wayland-protocols'
)
optdepends=(
  'fcitx5-anthy: Japanese virtual keyboard support'
  'fcitx5-chewing: Traditional Chinese virtual keyboard support'
  'fcitx5-chinese-addons: Simplified Chinese virtual keyboard support'
  'fcitx5-hangul: Korean virtual keyboard support'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"

  local _version
  _version=$(sed -n 's/^project(.* VERSION \([0-9.]*\)).*/\1/p' CMakeLists.txt)
  printf '%s.r%s.g%s' "$_version" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$_pkgname"

  local _wayland_protocols_dir
  # NOTE: ECM 使用驼峰变量，上游协议生成规则仍读取大写变量。
  _wayland_protocols_dir=$(pkg-config --variable=pkgdatadir wayland-protocols)
  export CFLAGS="${CFLAGS} -ffile-prefix-map=${srcdir}=."
  export CXXFLAGS="${CXXFLAGS} -ffile-prefix-map=${srcdir}=."

  rm -rf build

  cmake -B build -S . -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DENABLE_WAYLAND=ON \
    -DENABLE_X11=OFF \
    -DINSTALL_THEME=OFF \
    -DWAYLAND_PROTOCOLS_PKGDATADIR="$_wayland_protocols_dir" \
    -Wno-dev
  cmake --build build
}

package() {
  cd "$_pkgname"

  DESTDIR="$pkgdir" cmake --install build
}
