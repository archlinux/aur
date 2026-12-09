# SPDX-License-Identifier: 0BSD
# Maintainer: smiley <smiley@aur.archlinux.org>

pkgname=cosmic-ext-nightlight
pkgver=0.7.0
pkgrel=1
pkgdesc='Night light and screen tint for the COSMIC desktop'
arch=('x86_64')
url='https://github.com/cosmic-nightlight/cosmic-ext-nightlight'
license=('MPL-2.0')
depends=(
  'expat'
  'fontconfig'
  'gcc-libs'
  'glibc'
  # Owns the icon directories the package installs into.
  'hicolor-icon-theme'
  'libdrm'
  'libxkbcommon'
  # The privileged helper is launched through pkexec.
  'polkit'
  'wayland'
)
# Name used before 0.7.0. Only ever shipped from the release page, but a local
# install of it would collide with this package's files.
conflicts=('cosmic-nightlight')
makedepends=('cargo' 'git')
# Some crates build C code, which makepkg's C LTO flags break; upstream ships
# no separate debug package either.
options=('!lto' '!debug')
# Restores the unmodified gamma ramp when the package is removed.
install=cosmic-ext-nightlight.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('026162780ef9f1b9f569d9873f0cff14b059cf85a34b07e6ccb94ea10a9e3bab')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p nightlight-helper -p cosmic-ext-nightlight
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release -p nightlight-core
}

package() {
  cd "$pkgname-$pkgver"
  local bin="$pkgdir/usr/bin"
  local share="$pkgdir/usr/share"

  install -Dm755 target/release/cosmic-ext-nightlight-helper \
    "$bin/cosmic-ext-nightlight-helper"
  install -Dm755 target/release/cosmic-ext-nightlight \
    "$bin/cosmic-ext-nightlight"
  # Pre-0.7.0 names. A panel or user service started before an upgrade keeps
  # calling them until the next login or restart, so keep them pointing at the
  # new binaries.
  ln -s cosmic-ext-nightlight-helper "$bin/cosmic-nightlight-helper"
  ln -s cosmic-ext-nightlight "$bin/cosmic-nightlight"

  install -Dm644 data/io.github.cosmic_ext_nightlight.desktop \
    "$share/applications/io.github.cosmic_ext_nightlight.desktop"
  install -Dm644 data/io.github.cosmic_nightlight.desktop \
    "$share/applications/io.github.cosmic_nightlight.desktop"
  install -Dm644 data/io.github.cosmic_ext_nightlight.Settings.desktop \
    "$share/applications/io.github.cosmic_ext_nightlight.Settings.desktop"
  install -Dm644 data/io.github.cosmic_ext_nightlight.metainfo.xml \
    "$share/metainfo/io.github.cosmic_ext_nightlight.metainfo.xml"
  install -Dm644 data/icons/hicolor/scalable/apps/io.github.cosmic_ext_nightlight.svg \
    "$share/icons/hicolor/scalable/apps/io.github.cosmic_ext_nightlight.svg"
  install -Dm644 data/icons/hicolor/128x128/apps/io.github.cosmic_ext_nightlight.png \
    "$share/icons/hicolor/128x128/apps/io.github.cosmic_ext_nightlight.png"

  # Lets wheel/sudo members run the helper without an authentication prompt.
  install -Dm644 polkit/49-cosmic-ext-nightlight.rules \
    "$share/polkit-1/rules.d/49-cosmic-ext-nightlight.rules"

  # Optional daemon for schedule handling when the applet is not on the panel.
  # Shipped disabled, as in the .deb and .rpm; pacman never enables units.
  install -Dm644 debian/cosmic-ext-nightlight.user.service \
    "$pkgdir/usr/lib/systemd/user/cosmic-ext-nightlight.service"
  ln -s cosmic-ext-nightlight.service \
    "$pkgdir/usr/lib/systemd/user/cosmic-nightlight.service"

  install -Dm644 LICENSE "$share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$share/doc/$pkgname/README.md"
}
