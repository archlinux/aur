# Maintainer: ScriptSmith <adam@adamsm.com>
#
# Builds Insulr from the repository's main branch. Report problems at
# https://github.com/insulr/insulr/issues
pkgname=insulr-git
pkgver=0.1.0.r1.g0e4f7e3
pkgrel=1
pkgdesc='Terminals, browsers and apps, side by side'
arch=('x86_64' 'aarch64')
url='https://github.com/insulr/insulr'
license=('MIT OR Apache-2.0')
# GTK and WebKitGTK load GStreamer's plugins once something plays, and
# insulrd runs under systemd's user manager.
depends=('cairo' 'gdk-pixbuf2' 'glib2' 'glibc' 'graphene' 'gst-libav'
  'gst-plugins-base' 'gst-plugins-good' 'gtk4' 'hicolor-icon-theme'
  'libadwaita' 'libgcc' 'libsoup3' 'libxkbcommon' 'pango' 'systemd' 'vte4'
  'wayland' 'webkitgtk-6.0')
makedepends=('cargo' 'git')
optdepends=('org.freedesktop.secrets: keep secret values in the desktop keyring'
  'openssh: connect to other machines'
  'waypipe: run programs of other machines in application panes'
  'firefox: run in application panes and as the browser'
  'chromium: run in application panes and as the browser'
  'ghostty: the terminal for terminal panes'
  'kitty: the terminal for terminal panes'
  'alacritty: the terminal for terminal panes'
  'neovim: the editor for editor panes')
provides=('insulr')
conflicts=('insulr')
install=insulr.install
# Stripped programs can't name the functions in the reports they write when
# they crash. The onig crate builds Oniguruma from C, and lld, which Rust
# links with, can't read what GCC writes for its LTO.
options=('!strip' '!debug' '!lto')
source=('git+https://github.com/insulr/insulr.git')
sha256sums=('SKIP')

pkgver() {
  cd insulr
  local version
  version=$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -n 1)
  printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd insulr
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd insulr
  export RUSTUP_TOOLCHAIN=stable
  make CARGO_TARGET_DIR=target CARGOFLAGS=--frozen
}

check() {
  cd insulr
  export RUSTUP_TOOLCHAIN=stable
  make check CARGO_TARGET_DIR=target CARGOFLAGS=--frozen
}

package() {
  cd insulr
  make install CARGO_TARGET_DIR=target DESTDIR="$pkgdir" PREFIX=/usr \
    LICENSEDIR="/usr/share/licenses/$pkgname"
}
