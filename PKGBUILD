# Maintainer: federico.cerruti <cerruti.federico@gmail.com>

pkgname=regenschirm
_name=Regenschirm
pkgver=1.11.2
pkgrel=1
_appid=io.github.bartkrauler.Regenschirm
pkgdesc='Weather app for GNOME with official national forecasts, rain radar and warnings'
arch=('x86_64')
url='https://github.com/bartkrauler/Regenschirm'
license=('GPL-3.0-or-later')
depends=(
  'cairo'
  'dconf'
  'glib2'
  'glibc'
  'graphene'
  'gtk4'
  'hicolor-icon-theme'
  'libadwaita'
  'libgcc'
  'libshumate'
  'xdg-desktop-portal'
)
makedepends=('cargo')
optdepends=(
  'geoclue: automatic location'
  'gnome-shell: search provider and notification center widget'
)
# ring's C and assembly objects do not link with makepkg's LTO flags;
# upstream's release profile already enables thin LTO for the Rust code
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e1e57e38888deaea7cffc27fc3c2384ee398deab36e0d06575aa492ff1989f2e')

prepare() {
  cd "$_name-$pkgver"

  # The D-Bus services point to the Flatpak prefix
  sed -i 's|^Exec=/app/bin/|Exec=/usr/bin/|' data/*.service

  # Outside Flatpak, the binary prefers the schema and icons from its build
  # directory over the installed ones; do not compile those paths in
  sed -i '/cargo:rustc-env=REGENSCHIRM_DEV_SCHEMA_DIR/d' build.rs
  sed -i 's/option_env!("CARGO_MANIFEST_DIR")/None::<\&str>/' src/main.rs

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # The search provider test needs the schema, which is not installed yet
  mkdir -p "$srcdir/schemas"
  glib-compile-schemas --strict --targetdir="$srcdir/schemas" data
  GSETTINGS_SCHEMA_DIR="$srcdir/schemas" GSETTINGS_BACKEND=memory \
    cargo test --frozen --release --workspace
}

package() {
  cd "$_name-$pkgver"
  install -Dm755 target/release/regenschirm -t "$pkgdir/usr/bin/"
  install -Dm644 "data/$_appid.gschema.xml" -t "$pkgdir/usr/share/glib-2.0/schemas/"
  install -Dm644 "data/$_appid.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 "data/$_appid.metainfo.xml" -t "$pkgdir/usr/share/metainfo/"
  install -Dm644 "data/$_appid.search-provider.ini" \
    -t "$pkgdir/usr/share/gnome-shell/search-providers/"
  install -Dm644 "data/$_appid.service" "data/$_appid.SearchProvider.service" \
    -t "$pkgdir/usr/share/dbus-1/services/"
  install -Dm644 data/icons/hicolor/scalable/apps/*.svg \
    -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 data/icons/hicolor/scalable/actions/*.svg \
    -t "$pkgdir/usr/share/icons/hicolor/scalable/actions/"
}
