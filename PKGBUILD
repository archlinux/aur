# Maintainer: Tokyob0t <tokyob0t.business[at]proton.me>

pkgname=vivid-gradience
pkgver=0.7.1
pkgrel=1
pkgdesc="Preset-driven theming for GNOME — recolour libadwaita, GTK 3, GNOME Shell and Firefox from one palette"
arch=('any')
url="https://github.com/superuser-miguel/Vivid_Gradience"
license=('GPL-3.0-or-later')
depends=(
  'gtk4'
  'libadwaita'
  'libsoup3'
  'libportal-gtk4'
  'python'
  'python-gobject'
  'python-anyascii'
  'python-materialyoucolor'
)
makedepends=(
  'meson'
  'ninja'
  'blueprint-compiler'
  'pkgconf'
)
optdepends=(
  'adw-gtk3: GTK 3 application theming'
  'gnome-shell: GNOME Shell theming (with the User Themes extension)'
  'flatpak: Flatpak override management'
  'firefox: Firefox profile theming'
)
conflicts=('gradience')
provides=('gradience')

_submodule_commit=b7e18f6a92116e09dc2777f2aae789b9cf61d388

source=(
  "$pkgname-$pkgver.tar.gz::https://github.com/superuser-miguel/Vivid_Gradience/archive/refs/tags/v$pkgver.tar.gz"
  "Submodules-$_submodule_commit.tar.gz::https://github.com/hydroxycarbamide/Submodules/archive/$_submodule_commit.tar.gz"
)
sha256sums=(
  'd6b14d0d6af8c85f43e76635835f00b2ddcf96e11e0422eca576a71ad929d608'
  'ca684fa3fb741ae48f8201a954138e341bd86b132dbe47899b8a40f1311a3677'
)

prepare() {
  cp -a "$srcdir/Submodules-$_submodule_commit/." "$srcdir/Vivid_Gradience-$pkgver/data/submodules/"
}

build() {
  local meson_options=(
    --prefix=/usr
    --libexecdir=lib
    --sbindir=bin
    --buildtype=plain
    --auto-features=enabled
    --wrap-mode=nodownload
    -Db_lto=false
    -Db_pie=true
    -Dpython.bytecompile=1
  )

  meson setup build "$srcdir/Vivid_Gradience-$pkgver" "${meson_options[@]}"
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
  install -Dm644 "$srcdir/Vivid_Gradience-$pkgver/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
