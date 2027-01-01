pkgname=zestshell
pkgver=0.1.12
_tag=v0.1.12
pkgrel=1
pkgdesc="Bar, tray, launcher, notifications, polkit agent, wallpaper and settings for Hyprland and zestwm"
arch=('x86_64')
url="https://github.com/lemonxah/zestshell"
license=('MIT')
options=('!lto' '!debug')
depends=(
  'cliphist'
  'dbus'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'libglvnd'
  'libxkbcommon'
  'wayland'
  'wl-clipboard'
)
makedepends=('cargo')
provides=('notification-daemon' 'polkit-agent')
optdepends=(
  'adw-gtk-theme: light and dark GTK 3 programs'
  'bluez-utils: Bluetooth'
  'bubblewrap: read videos in a sandbox'
  'curl: covers of songs and calendars that are on the internet'
  'ffmpeg: videos as wallpaper and recordings of the screen'
  'headsetcontrol: batteries of more wireless headsets'
  'hyprland: workspaces, window titles, monitors'
  'networkmanager: Wi-Fi and VPN'
  'papirus-icon-theme: icons in the colour of the wallpaper'
  'pipewire-pulse: change the volume, mixer'
  'polkit: administrator passwords, and settings of the whole computer'
  'power-profiles-daemon: power profiles'
  'upower: batteries'
  'xdg-desktop-portal: choose files'
  'zestlogin: lock screen, and settings of the login screen'
  'zestterm: terminal, with settings in the settings app'
  'zestwm: compositor, with a colour picker'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('3544727b629cf89d1ff11cc30b3f263072b981cf4bb5ee5fd4c3c2ddc694cee9')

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
  if [[ -f shell/data/LICENSE ]]; then
    install -Dm644 shell/data/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.unicode"
  fi
}
