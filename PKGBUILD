# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=appmanager
_app_id=com.github.AppManager
pkgver=4.0.2
pkgrel=2
_zsync_rs_ver=0.3.0
pkgdesc="MacOS style AppImage installer and management application"
arch=('x86_64')
url="https://github.com/kem-a/AppManager"
license=('GPL-3.0-or-later')
depends=(
  'bubblewrap'
  'ca-certificates-utils'
  'dwarfs'
  'fuse3'
  'glib-networking'
  'gnutls'
  'gtk4'
  'json-glib'
  'libadwaita'
  'libgcc'
  'libgee'
  'libseccomp'
  'libsecret'
  'libsoup3'
  'squashfs-tools'
  'squashfuse'
  'wayland'
  'xdg-dbus-proxy'
)
makedepends=(
  'cargo'
  'meson'
  'vala'
)
checkdepends=(
  'appstream'
  'desktop-file-utils'
)
optdepends=('appimage-thumbnailer: generate thumbnails for AppImages')
source=("AppManager-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "https://static.crates.io/crates/zsync-rs/zsync-rs-${_zsync_rs_ver}.zip")
noextract=("zsync-rs-${_zsync_rs_ver}.zip")
sha256sums=('7573eab08c6ceeb76b63851db7241f8d71217fccdbc27d2ad130c4d15cee1024'
            'adcdeb2c59a85783aa6062d6d27d09d4693c98b3f03f64c120af0b9fa7bb8a0e')

prepare() {
  mkdir -p "zsync-rs-${_zsync_rs_ver}"
  bsdtar xf "zsync-rs-${_zsync_rs_ver}.zip" -C "zsync-rs-${_zsync_rs_ver}"

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --manifest-path "zsync-rs-${_zsync_rs_ver}/Cargo.toml" \
    --locked --target host-tuple
}

build() {
  pushd "zsync-rs-${_zsync_rs_ver}"
  CFLAGS+=" -ffat-lto-objects"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --bin zsync
  popd

  local meson_options=(
    -Dbundle_dwarfs=false
    -Dbundle_zsync=false
    -Dbundle_unsquashfs=false
    -Dbundle_squashfuse=false
    -Dseccomp=enabled
    -Dwayland_security_context=enabled
  )

  arch-meson "AppManager-$pkgver" build "${meson_options[@]}"
  meson compile -C build
}

check() {
  appstreamcli validate --no-net "AppManager-$pkgver/data/${_app_id}.metainfo.xml"
  desktop-file-validate "build/data/${_app_id}.desktop"
}

package() {
  meson install -C build --no-rebuild --destdir "$pkgdir"

  install -Dm755 "zsync-rs-${_zsync_rs_ver}/target/release/zsync" \
    "$pkgdir/usr/bin/zsync-rs"

  # Remove compiled schemas
  rm -v "$pkgdir/usr/share/glib-2.0/schemas/gschemas.compiled"
}
