# Maintainer: Euroysx <86921629+Euroysx@users.noreply.github.com>

pkgname=asciiwm
pkgver=1.8.0
pkgrel=4
pkgdesc='Infinite canvas Wayland compositor drawn in characters, in a window or as the window manager'
arch=(x86_64 aarch64)
url='https://github.com/Euroysx/asciiwm'
license=(GPL-3.0-or-later)
depends=(
  bash cairo dbus fontconfig foot fuzzel gcc-libs glibc grim gtk4 gtk4-layer-shell json-c
  libdisplay-info libinput libnotify libxkbcommon mesa pam pango python python-cairo python-gobject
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
  'playerctl: media keys as the window manager'
  'xdg-desktop-portal-gtk: file dialogs as the window manager'
  'xdg-desktop-portal-wlr: screen sharing as the window manager'
)
# The Rust libraries, pinned by Cargo.lock and packed by the project, so the build is offline.
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "$url/releases/download/libraries-1/asciiwm-vendor.tar.xz"
        "asciiwm-27c7e40.patch::$url/commit/27c7e40898b081a4cfa624c590c92ef0d786af97.patch"
        "asciiwm-5e00999.patch::$url/commit/5e00999ec0aeeddd8ffeafe232ad55b46af33b8b.patch"
        "asciiwm-d240b3d.patch::$url/commit/d240b3d91804f4c5ddd784b02930400c79d1bc58.patch"
        "asciiwm-fb07946.patch::$url/commit/fb079469c1f6dd5803474526ee94e72fff840765.patch")
install=$pkgname.install
noextract=(asciiwm-vendor.tar.xz)
sha256sums=('85773cf0d5d9c279e855ec66d0150164ea08802c52c7bd21e66c03597081e675'
            '0250f82eebb0ab16c76046a3186519fd5dd909a68740d1926067383c01e1eff1'
            '58788f6b8576b0541e4bafdd6766b29a3b51187f0b78fa21703f06144ba22f8f'
            'f3016c96d43f095ef488ab319dc83c4a1681723949abcab82e46590875ed548c'
            '8fc6d0663cc0209d4d6b67cd55d8cc99bbd5ffefc1111e456120b53fbd2e48d7'
            'bb6d6a4d5a17d7c08fa537b9b9fcd477876d1e854312a9d8acca7fbb07a32744')

prepare() {
  # Keep localized dates in the ASCII clock style until the next upstream release.
  patch -d "$pkgname-$pkgver" -Np1 --fuzz=0 -i "$srcdir/asciiwm-27c7e40.patch"
  # Backport the system tray, menu tooltip fix and duplicate applet filter.
  patch -d "$pkgname-$pkgver" -Np1 --fuzz=0 --no-backup-if-mismatch -i "$srcdir/asciiwm-5e00999.patch"
  patch -d "$pkgname-$pkgver" -Np1 --fuzz=0 -i "$srcdir/asciiwm-d240b3d.patch"
  patch -d "$pkgname-$pkgver" -Np1 --fuzz=0 -i "$srcdir/asciiwm-fb07946.patch"
  cd "$pkgname-$pkgver/compositor"
  bsdtar -xf "$srcdir/asciiwm-vendor.tar.xz"
  # Two small fixes to libraries, used as path overrides: the vendored files keep their checksums.
  cp -a vendor/smithay fixed-smithay
  cp -a vendor/winit-wayland fixed-winit-wayland
  patch -d fixed-smithay -Np1 -i "$PWD/../build/pointer-enter.patch"
  patch -d fixed-winit-wayland -Np1 -i "$PWD/../build/host-link.patch"
}

build() {
  cd "$pkgname-$pkgver/compositor"
  export CARGO_HOME="$srcdir/cargo-home" CARGO_TARGET_DIR=target
  # The same settings as the project's own setup.sh, which its tests cover.
  export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_OPT_LEVEL=2 CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
  export RUSTFLAGS+=" --remap-path-prefix=$srcdir=/usr/src"
  cargo --config "paths=['fixed-smithay','fixed-winit-wayland']" build --release --frozen
}

check() {
  cd "$pkgname-$pkgver"
  compositor/target/release/asciiwm --config config/asciiwm.toml --check-config
}

package() {
  cd "$pkgname-$pkgver"
  lib/stage.sh "$pkgdir" compositor/target/release/asciiwm
  install -Dm644 NOTICE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md CHANGELOG.md docs/GUIDE.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
