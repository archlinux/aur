# Maintainer: Hiroyuki Ikegami
pkgname=fcitx5-dll-git
pkgver=r35.dd8cea4
pkgrel=1
pkgdesc="SKK-style input method for Fcitx5 that ranks candidates by context"
arch=('x86_64' 'aarch64')
url="https://github.com/ikegam/fcitx5-dll"
license=('GPL-3.0-or-later')
depends=('fcitx5' 'libskk' 'skk-jisyo' 'glib2' 'gcc-libs' 'glibc')
makedepends=('git' 'cmake' 'cargo' 'gettext')
provides=('fcitx5-dll')
conflicts=('fcitx5-dll')
source=("git+https://github.com/ikegam/fcitx5-dll.git")
sha256sums=('SKIP')
options=('!lto')

pkgver() {
  cd fcitx5-dll
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd fcitx5-dll/rust
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  export RUSTUP_TOOLCHAIN=stable CARGO_NET_OFFLINE=true
  cmake -B build -S fcitx5-dll \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_BUILD_TYPE=None \
    -DENABLE_TEST=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
