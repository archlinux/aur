pkgname=zestterm
pkgver=0.1.2
_tag=v0.1.2
pkgrel=1
pkgdesc="GPU terminal emulator with tabs, panes, detachable sessions and a mode for text consoles"
arch=('x86_64')
url="https://github.com/lemonxah/zestterm"
license=('MIT')
options=('!lto' '!debug')
depends=(
  'fontconfig'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libglvnd'
  'libinput'
  'libx11'
  'libxcb'
  'libxfixes'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'seatd'
  'systemd-libs'
  'ttf-font'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'git: repository state in the status line'
  'libnotify: notifications from programs in the terminal'
  'xdg-utils: open links'
)
makedepends=('cargo' 'pkgconf')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('cb91438eb11f4172a4c79668662fa9d16532cb7845779e93ed016228427b14c6')

prepare() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$pkgname-${_tag#v}"
  pkg/stage.sh "$pkgdir/usr" target/release
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
