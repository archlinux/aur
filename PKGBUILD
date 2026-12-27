# Maintainer: Euroysx <86921629+Euroysx@users.noreply.github.com>

pkgname=asciiwm
pkgver=1.8.0
pkgrel=5
_commit=4b57ffced0781135f937ec2b9fb63570ea49b6f2
pkgdesc='Infinite canvas Wayland compositor drawn in characters, in a window or as the window manager'
arch=(x86_64 aarch64)
url='https://github.com/Euroysx/asciiwm'
license=(GPL-3.0-or-later)
depends=(
  bash cairo dbus fontconfig foot fuzzel gcc-libs glibc grim gtk4 gtk4-layer-shell json-c
  libdisplay-info libinput libnotify libpulse libxkbcommon mesa pam pango playerctl python python-cairo python-gobject
  seatd systemd-libs ttf-dejavu util-linux wayland wl-clipboard xwayland-satellite
)
makedepends=(libglvnd pkgconf rust wayland-protocols)
optdepends=(
  'swayidle: lock or sleep screen when idle'
  'greetd: the login screen (awm login on)'
  'noto-fonts-cjk: AsciiWm in Chinese or Japanese'
  'ffmpeg: record the canvas'
  'wireplumber: volume keys as the window manager'
  'brightnessctl: brightness keys as the window manager'
  'xdg-desktop-portal-gtk: file dialogs as the window manager'
  'xdg-desktop-portal-wlr: screen sharing as the window manager'
)
# The Rust libraries, pinned by Cargo.lock and packed by the project, so the build is offline.
# Pin the upstream snapshot including the previous backports and lyric spectrum.
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz"
        "$url/releases/download/libraries-1/asciiwm-vendor.tar.xz")
install=$pkgname.install
noextract=(asciiwm-vendor.tar.xz)
sha256sums=('e279a8b52e51d8c9bc2142429711016a5aa44bcb9eb51f4458a67d4490bae2dd'
            '0250f82eebb0ab16c76046a3186519fd5dd909a68740d1926067383c01e1eff1')

prepare() {
  cd "$pkgname-$_commit/compositor"
  bsdtar -xf "$srcdir/asciiwm-vendor.tar.xz"
  # Two small fixes to libraries, used as path overrides: the vendored files keep their checksums.
  cp -a vendor/smithay fixed-smithay
  cp -a vendor/winit-wayland fixed-winit-wayland
  patch -d fixed-smithay -Np1 -i "$PWD/../build/pointer-enter.patch"
  patch -d fixed-winit-wayland -Np1 -i "$PWD/../build/host-link.patch"
}

build() {
  cd "$pkgname-$_commit/compositor"
  export CARGO_HOME="$srcdir/cargo-home" CARGO_TARGET_DIR=target
  # The same settings as the project's own setup.sh, which its tests cover.
  export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_OPT_LEVEL=2 CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
  export RUSTFLAGS+=" --remap-path-prefix=$srcdir=/usr/src"
  cargo --config "paths=['fixed-smithay','fixed-winit-wayland']" build --release --frozen
}

check() {
  cd "$pkgname-$_commit"
  compositor/target/release/asciiwm --config config/asciiwm.toml --check-config
}

package() {
  cd "$pkgname-$_commit"
  lib/stage.sh "$pkgdir" compositor/target/release/asciiwm
  install -Dm644 NOTICE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md CHANGELOG.md docs/GUIDE.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
