# Maintainer: sumerjakhar78 (AUR), sumerchoudhary78 (GitHub)
pkgname=hyprlume
pkgver=2.7.0
pkgrel=1
pkgdesc='Pure-Rust Wayland desktop environment built with GPUI and hyprlume-comp (niri fork)'
arch=('x86_64' 'aarch64')
url='https://github.com/sumerchoudhary78/hyprlume'
license=('MIT' 'Apache-2.0' 'GPL-3.0-or-later' 'OFL-1.1' 'ISC')
depends=(
  'glibc'
  'gcc-libs'
  'dbus'
  'polkit'
  'glib2'
  'systemd'
  'wayland'
  'libxkbcommon'
  'libinput'
  'mesa'
  'seatd'
  'swaybg'
  'pango'
  'cairo'
  'fontconfig'
  'freetype2'
  'pipewire'
  'wireplumber'
  'xdg-utils'
  'inter-font'
  'ttf-jetbrains-mono'
)
makedepends=('cargo' 'git' 'pkgconf' 'clang' 'glib2-devel')
optdepends=(
  'swaylock: Wayland session locking with PAM'
  'swayidle: opt-in Wayland idle policy and logind sleep hooks'
  'xdg-desktop-portal-gtk: file dialogs and desktop portals'
  'xdg-desktop-portal-gnome: screen sharing and screencast portal'
  'wl-clipboard: opt-in text clipboard history'
  'grim: Wayland screenshots'
  'slurp: capture region selection'
  'playerctl: MPRIS media-key playback control'
  'brightnessctl: backlight control for brightness keys'
  'udisks2: removable drive mounting and safe removal'
  'gnome-keyring: Secret Service keyring integration'
  'networkmanager: native Wi-Fi connectivity service'
  'bluez: native Bluetooth connectivity service'
  'upower: system battery status'
  'power-profiles-daemon: power profile selection'
  'wlsunset: night light'
  'gammastep: night light (alternative to wlsunset)'
  'tesseract: text from a screen region (OCR)'
  'tesseract-data-eng: English OCR language data'
  'wf-recorder: screen recording'
  'ffmpeg: GIF export of screen recordings'
  'satty: annotate screenshots'
  'swappy: annotate screenshots (alternative to satty)'
  'hyprpicker: colour picker (>pick)'
  'plocate: fast file search in the launcher'
  'fd: file search in the launcher (when plocate is absent)'
  'libcanberra: notification sounds'
)
# GCC LTO objects in native Cargo build dependencies cannot be linked by
# rust-lld. Cargo's own thin LTO remains enabled in the release profile.
options=('!lto')
source=(
  "git+$url.git#tag=v$pkgver"
  "git+${url}-comp.git#tag=v$pkgver"
)
sha256sums=('SKIP' 'SKIP')

prepare() {
  export CARGO_HOME="$srcdir/cargo-home"
  export RUSTUP_TOOLCHAIN=stable
  cd "$srcdir/hyprlume"
  cargo fetch --target "$CARCH-unknown-linux-gnu"
  cd "$srcdir/hyprlume-comp"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  export CARGO_HOME="$srcdir/cargo-home"
  export RUSTUP_TOOLCHAIN=stable
  cd "$srcdir/hyprlume"
  CARGO_TARGET_DIR=target cargo build --release -p hyprlume-shell --features gpui-backend
  cd "$srcdir/hyprlume-comp"
  CARGO_TARGET_DIR=target cargo build --release --frozen --bin niri
}

check() {
  export CARGO_HOME="$srcdir/cargo-home"
  export RUSTUP_TOOLCHAIN=stable
  cd "$srcdir/hyprlume"
  CARGO_TARGET_DIR=target cargo test --workspace
}

package() {
  cd "$srcdir/hyprlume"
  install -Dm755 target/release/hyprlume-shell "$pkgdir/usr/bin/hyprlume-shell"
  install -Dm755 "$srcdir/hyprlume-comp/target/release/niri" "$pkgdir/usr/bin/hyprlume-comp"
  install -Dm755 packaging/session/hyprlume-session "$pkgdir/usr/bin/hyprlume-session"
  install -Dm644 packaging/session/hyprlume.desktop "$pkgdir/usr/share/wayland-sessions/hyprlume.desktop"
  install -Dm644 packaging/systemd/hyprlume-shell.service "$pkgdir/usr/lib/systemd/user/hyprlume-shell.service"
  install -Dm644 packaging/systemd/hyprlume-session.target "$pkgdir/usr/lib/systemd/user/hyprlume-session.target"
  install -Dm644 packaging/portals/hyprlume-portals.conf "$pkgdir/usr/share/xdg-desktop-portal/hyprlume-portals.conf"
  install -Dm644 "$srcdir/hyprlume-comp/resources/hyprlume-comp.kdl" "$pkgdir/usr/share/hyprlume/hyprlume-comp.kdl"
  install -Dm644 assets/hyprlume.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/hyprlume.svg"
  install -Dm644 assets/backgrounds/caldera.jpg "$pkgdir/usr/share/hyprlume/backgrounds/caldera.jpg"
  install -Dm644 assets/backgrounds/lock.svg "$pkgdir/usr/share/hyprlume/backgrounds/lock.svg"
  install -Dm644 assets/fonts/instrument-serif/InstrumentSerif-Regular.ttf "$pkgdir/usr/share/fonts/TTF/InstrumentSerif-Regular.ttf"
  install -Dm644 packaging/io.github.sumerchoudhary78.hyprlume.desktop "$pkgdir/usr/share/applications/io.github.sumerchoudhary78.hyprlume.desktop"
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
  install -Dm644 "$srcdir/hyprlume-comp/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-GPL-3.0"
  install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm644 assets/fonts/instrument-serif/OFL.txt "$pkgdir/usr/share/licenses/$pkgname/InstrumentSerif-OFL.txt"
  install -Dm644 assets/fonts/lucide/LICENSE "$pkgdir/usr/share/licenses/$pkgname/Lucide-ISC.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
