# Maintainer: Thomas Ludwig <business at tludwig dot dev>

_pkgname="rillway"
pkgname="$_pkgname-git"
pkgver=r121.0742623
pkgrel=1
pkgdesc="A Wayland desktop shell built with Rust and Slint"
arch=('x86_64')
url="https://github.com/eliteSchwein/rillway"
# Rillway itself has no license file yet. MIT covers the matugen templates, OFL-1.1 the font,
# Unicode-3.0 the names of the emojis.
license=('LicenseRef-rillway' 'MIT' 'OFL-1.1' 'Unicode-3.0')
provides=("$_pkgname")
conflicts=("$_pkgname")

# wayland and libglvnd are loaded at runtime, so they do not show up as linked libraries.
depends=(
  curl
  fontconfig
  freetype2
  glib2
  glibc
  libgcc
  libglvnd
  libstdc++
  libxkbcommon
  pam
  systemd
  wayland
)
makedepends=(
  cargo
  git
)
optdepends=(
  'bluez: Bluetooth status and devices'
  'brightnessctl: change the brightness of built-in screens'
  'cava: visualizer for the music'
  'fprintd: unlock with a fingerprint'
  'hypridle: lock the screen after some time'
  'hyprsunset: night light'
  'khal: events in the calendar'
  'libpulse: choose audio devices and change the volume of players'
  'matugen: colors of the wallpaper for other applications'
  'networkmanager: Wi-Fi, wired connections and VPNs'
  'noto-fonts-emoji: emojis'
  'nvidia-utils: usage of NVIDIA graphics cards'
  'pacman-contrib: available package updates'
  'paru: available updates from the AUR'
  'pipewire: show which applications record, and the visualizer'
  'pipewire-audio: sounds of the lock screen'
  'power-profiles-daemon: switch the power profile'
  'uwsm: start the compositor so that the user service works'
  'vulkan-icd-loader: Vulkan renderer for the windowed preview'
  'wireplumber: audio status and volume'
  'wtype: paste emojis into the focused window'
  'xdg-desktop-portal: file dialogs in the settings'
  'xdg-desktop-portal-hyprland: screen sharing with the picker of Rillway'
  'yay: available updates from the AUR'
)

source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

# The build script of skia-bindings downloads a prebuilt Skia, so this needs the internet.
build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --release --frozen
}

# scripts/install.sh refuses to run as root, which fakeroot looks like.
package() {
  cd "$_pkgname"
  install -Dm755 target/release/rillway -t "$pkgdir/usr/bin/"
  # The desktop portal starts Rillway under this name.
  ln -s rillway "$pkgdir/usr/bin/rillway-share-picker"

  install -Dm644 scripts/rillway.service -t "$pkgdir/usr/lib/systemd/user/"
  sed -i 's|@PREFIX@|/usr|' "$pkgdir/usr/lib/systemd/user/rillway.service"

  install -Dm644 README.md deploy.example.cfg -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 matugen/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.matugen"
  install -Dm644 ui/fonts/OFL.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE.font"
  install -Dm644 emojis/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.emojis"
}
