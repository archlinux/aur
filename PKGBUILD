pkgname=zestwm
pkgver=0.1.2
_tag=v0.1.2
pkgrel=1
pkgdesc="Tiling Wayland compositor"
arch=('x86_64')
url="https://github.com/lemonxah/zestwm"
license=('MIT')
options=('!lto' '!debug')
depends=(
  'fontconfig'
  'gcc-libs'
  'glibc'
  'libglvnd'
  'libinput'
  'libxkbcommon'
  'mesa'
  'seatd'
  'systemd-libs'
  'wayland'
  'xorg-xwayland'
)
optdepends=(
  'grim: screenshots of an area, with slurp'
  'libx11: run in a window of an X11 session'
  'libxcursor: run in a window of an X11 session'
  'libxi: run in a window of an X11 session'
  'libxkbcommon-x11: run in a window of an X11 session'
  'slurp: choose what to share'
  'xdg-desktop-portal-gtk: file dialogs and other requests of programs'
  'xdg-desktop-portal-wlr: screen sharing'
  'zestshell: bar, launcher and settings app'
  'zestterm: the terminal that Super+Return opens'
)
makedepends=('cargo' 'git' 'pkgconf')
backup=('etc/xdg/xdg-desktop-portal-wlr/zestwm')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('5645da1de8f65dd9a601cc4d9d663acb5a89205b661337cb738b69777fd5184f')

prepare() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR="${ZESTWM_TARGET_DIR:-target}"
  cargo build --frozen --release
}

package() {
  cd "$pkgname-${_tag#v}"
  pkg/stage.sh "$pkgdir/usr" "${ZESTWM_TARGET_DIR:-target}/release"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
