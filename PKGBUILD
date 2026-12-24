# Maintainer: mahirsn <mahirsuna72@gmail.com>
#
# Installed from source before? Uninstall that first (docs/install.md): its login sessions are
# in the way of this package's.

pkgname=digit-git
pkgver=r486.c1b4e3f
pkgrel=1
pkgdesc='A calm GTK4 desktop for Hyprland and niri'
arch=(x86_64)
url='https://github.com/altugcetin/digit'
license=(MIT)
depends=(
  gtk4 gtk4-layer-shell glib2 cairo pango gdk-pixbuf2 graphene wayland pam
  gvfs polkit upower playerctl wtype curl slurp xdg-desktop-portal-gtk
  ttf-material-symbols-variable ttf-readex-pro-variable ttf-rubik-vf
)
makedepends=(cargo git)
optdepends=(
  'hyprland: compositor for the "Hyprland with Digit" session'
  'xdg-desktop-portal-hyprland: screen sharing on Hyprland'
  'niri: compositor for the "niri with Digit" session'
  'xdg-desktop-portal-gnome: screen sharing on niri'
  'kitty: terminal for Super+Return when no other is installed'
  'pipewire-pulse: volume and the sound mixer'
  'wireplumber: volume when the PulseAudio connection is missing'
  'networkmanager: Wi-Fi and network in Control Center and Settings'
  'bluez: Bluetooth in Control Center and Settings'
  'power-profiles-daemon: power modes in Control Center'
  'fwupd: firmware updates in Settings'
  'wl-clipboard: screenshots stay on the clipboard after Snap closes'
  'tesseract: copying text from a screenshot'
  'scrcpy: mirroring a phone screen'
  'android-tools: mirroring a phone over USB'
  'bubblewrap: thumbnails from other apps in Digit Files'
  '7zip: 7z, RAR and password-protected archives in Digit Files'
  'libjxl: JPEG XL app icons in Digit Store'
  'flatpak: apps from Flathub in Digit Store'
  'archlinux-appstream-data: system apps in Digit Store'
  'packagekit: installing drivers and packages from Settings and Files'
  'gvfs-mtp: phones plugged in over USB in Digit Files'
  'gvfs-afc: iPhones plugged in over USB in Digit Files'
  'kdeconnect: phones over Wi-Fi in Digit Files'
  'gst-plugins-good: video and audio previews in Digit Files'
  'gst-libav: more video formats in Digit Files'
  'gpu-screen-recorder: screen recording'
  'openrgb: device lighting in Settings'
  'cava: the audio visualizer'
  'squashfs-tools: opening AppImages in Digit Store'
  'fuse2: running AppImages'
  'adw-gtk-theme: GTK 3 apps in the Digit look'
  'breeze: Qt apps in the Digit look'
  'qt6ct: Qt apps following Digit colors'
)
provides=(digit)
conflicts=(digit)
backup=(etc/pam.d/digit)
install=digit.install
source=("digit::git+$url.git")
sha256sums=(SKIP)

pkgver() {
  cd digit
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd digit
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd digit
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  make build CARGO_FLAGS=--frozen
}

package() {
  cd digit
  # The fonts are packages of their own here.
  make install DESTDIR="$pkgdir" PREFIX=/usr FONTS=
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
