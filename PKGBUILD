# Maintainer: ScriptSmith <adam@adamsm.com>
#
# Builds a release of Insulr from its tarball. Report problems at
# https://github.com/insulr/insulr/issues
pkgname=insulr
pkgver=0.1.0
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
makedepends=('cargo')
optdepends=('org.freedesktop.secrets: keep secret values in the desktop keyring'
  'openssh: connect to other machines'
  'waypipe: run programs of other machines in application panes'
  'firefox: run in application panes and as the browser'
  'chromium: run in application panes and as the browser'
  'ghostty: the terminal for terminal panes'
  'kitty: the terminal for terminal panes'
  'alacritty: the terminal for terminal panes'
  'neovim: the editor for editor panes')
install=insulr.install
# Stripped programs can't name the functions in the reports they write when
# they crash. The onig crate builds Oniguruma from C, and lld, which Rust
# links with, can't read what GCC writes for its LTO.
options=('!strip' '!debug' '!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# updpkgsums writes the checksum in place of this once the release is
# tagged. See The Arch packages in docs/development/index.md.
sha256sums=('02c98fc4d8cc94cc2d2606f400506901aa926b032f1347113c0ea3b615c7c85b')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  make CARGO_TARGET_DIR=target CARGOFLAGS=--frozen INSULR_RELEASE=1
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  make check CARGO_TARGET_DIR=target CARGOFLAGS=--frozen INSULR_RELEASE=1
}

package() {
  cd "$pkgname-$pkgver"
  make install CARGO_TARGET_DIR=target DESTDIR="$pkgdir" PREFIX=/usr \
    LICENSEDIR="/usr/share/licenses/$pkgname"
}
