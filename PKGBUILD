# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=skykeep
pkgver=0.5.0
pkgrel=1
pkgdesc="Native iCloud apps: Notes, Reminders, Calendar, Contacts, Drive and Photos, offline and in sync"
arch=('x86_64' 'aarch64')
url="https://github.com/YashwanthKamireddi/Skykeep"
license=('GPL-3.0-only')
# What the binary links (readelf -d), plus the GStreamer plugins it loads for
# videos: base and good for the elements, libav for H.264 and HEVC.
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gst-libav'
         'gst-plugins-base' 'gst-plugins-base-libs' 'gst-plugins-good' 'gstreamer'
         'gtk3' 'hicolor-icon-theme' 'libgcc' 'libheif' 'libsoup3' 'webkit2gtk-4.1')
makedepends=('rust' 'nodejs' 'npm' 'pkgconf')
# The keyring is spoken to over D-Bus, so it needs a Secret Service, not libsecret.
optdepends=('org.freedesktop.secrets: stay signed in'
            'fuse3: iCloud Drive and Photos as folders in the file manager'
            'nautilus-python: Send to iPhone in the GNOME Files menu')
# !lto: makepkg's -flto=auto turns the C and assembly in ring and sqlite into
# bitcode that links to nothing. !debug: the release profile strips symbols.
options=('!lto' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('8a285e1cb9b1e442f0b584e0915cfb2911f8d352a21da9a3de4c91dd8ceec286')

prepare() {
  cd "Skykeep-${pkgver}"

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
  npm ci --no-audit --no-fund
}

build() {
  cd "Skykeep-${pkgver}"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # the web front end first, cargo builds it into the binary
  npm run build
  cargo build --release --frozen -p quince-app
}

package() {
  cd "Skykeep-${pkgver}"

  # Upstream's install target: the program, launchers, icons, metainfo,
  # search providers and file manager menus. Its default BIN is target/release.
  make -C packaging/linux install DESTDIR="$pkgdir" PREFIX=/usr
}
