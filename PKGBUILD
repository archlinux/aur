pkgname=zestshell
pkgver=0.1.5
_tag=v0.1.5
pkgrel=1
pkgdesc="Bar, launcher, notifications, wallpaper and settings for Hyprland"
arch=('x86_64')
url="https://github.com/lemonxah/zestshell"
license=('MIT')
options=('!lto' '!debug')
depends=(
  'dbus'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'libglvnd'
  'libxkbcommon'
  'wayland'
)
makedepends=('cargo')
optdepends=(
  'adw-gtk-theme: light and dark GTK 3 programs'
  'bluez-utils: Bluetooth'
  'bubblewrap: read videos in a sandbox'
  'cliphist: clipboard history'
  'curl: covers of songs that are on the internet'
  'ffmpeg: videos as wallpaper'
  'hyprland: workspaces, window titles, monitors'
  'libpulse: change the volume'
  'networkmanager: Wi-Fi'
  'papirus-icon-theme: icons in the colour of the wallpaper'
  'pavucontrol: mixer'
  'polkit: administrator passwords, and settings of the whole computer'
  'power-profiles-daemon: power profiles'
  'upower: battery'
  'wl-clipboard: clipboard history'
  'xdg-desktop-portal: choose files'
  'zestlogin: lock screen, and settings of the login screen'
  'zestterm: terminal, with settings in the settings app'
  'zestwm: compositor, with a colour picker'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('92c8ada024663e57a1c3f1dc781330e8f17405a8aa8a01029a73ac95fb408d2a')

prepare() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --workspace --frozen --release
}

package() {
  cd "$pkgname-${_tag#v}"
  pkg/stage.sh "$pkgdir/usr" target/release
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 crates/ui/icons/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.lucide"
}
