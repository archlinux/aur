# Maintainer: Rikka <ayasa0520@gmail.com>
pkgname=waydroid-helper
pkgver=0.3.5
pkgrel=2
pkgdesc="GUI for Waydroid configuration, extensions, embedded windows and gamepad mapping"
arch=('x86_64' 'aarch64')
_upstream=https://github.com/waydroid-helper
url="$_upstream/$pkgname"
license=('GPL-3.0-or-later' 'LGPL-2.1-only' 'LGPL-2.1-or-later' 'Apache-2.0' 'Zlib' 'LicenseRef-Valve-Controller-Artwork')
depends=(
  'android-tools' 'fakeroot' 'polkit' 'unzip' 'waydroid'
  'python' 'python-aiofiles' 'python-cairo' 'python-dbus' 'python-gobject>=3.50.0'
  'python-httpx' 'python-pywayland' 'python-yaml'
  'gtk4>=1:4.24' 'libadwaita' 'librsvg' 'libshumate' 'vte4'
  'cairo' 'glib2' 'glibc' 'graphene' 'hidapi' 'libdrm' 'libevdev' 'libgcc' 'libgudev' 'libx11'
  'libxkbcommon' 'libxkbcommon-x11' 'pixman' 'wayland' 'wlroots0.20'
)
makedepends=(
  'dbus' 'desktop-file-utils' 'gettext' 'glib2-devel' 'gobject-introspection'
  'meson>=1.8' 'ninja' 'systemd' 'wayland-protocols'
)
optdepends=('bindfs: shared folders support')

# Keep these revisions in sync with the Meson wraps in the release archive.
_casilda=abb43362fc6ffcb24ffd5c0def2bc4a853ab9c33
_libmanette=f04d4ebaac8043dc54570769f441ef421ba7042a
source=(
  "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
  "casilda-$_casilda.tar.gz::$_upstream/casilda/archive/$_casilda.tar.gz"
  "libmanette-$_libmanette.tar.gz::$_upstream/libmanette/archive/$_libmanette.tar.gz"
)
sha256sums=(
  '8ab2dfee3138bff86e9b8e8b37e4cc5cabd0643be57cb775e6c6e71372752987'
  'c819cf8c308eb9e9f9574b6a1b30c802f67a09980e9aab1e29ee3f0e0563378f'
  '909afc1a9d6a7ebfda13fd9ded30ddaebdd494433859ac1e6504b42433294384'
)

# Release archives are pinned by makepkg. Meson chooses their destination
# from the wrap, which may include the revision in newer releases.
_subproject_dir() {
  local directory
  directory=$(sed -n 's/^directory[[:space:]]*=[[:space:]]*//p' "subprojects/$1.wrap")
  [[ $directory == "$1" || $directory == "$1-$2" ]] || return 1
  printf 'subprojects/%s\n' "$directory"
}

prepare() {
  cd "$srcdir/$pkgname-$pkgver"
  local project revision destination
  for project in casilda libmanette; do
    revision="_$project"
    destination=$(_subproject_dir "$project" "${!revision}") || return 1
    cp -aT "$srcdir/$project-${!revision}" "$destination"
  done
}

build() {
  arch-meson "$pkgname-$pkgver" build --libdir=lib \
    -Dembedded_window=enabled -Dgamepad=enabled
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir" --no-rebuild
  cd "$srcdir/$pkgname-$pkgver"

  # The launcher loads Casilda from its private directory. Relocate the fork's
  # library and typelib together so the system Casilda can coexist with it.
  sh packaging/obs/install-private-casilda.sh "$pkgdir" /usr/lib
  local project revision destination
  for project in casilda libmanette; do
    revision="_$project"
    destination=$(_subproject_dir "$project" "${!revision}") || return 1
    install -Dm644 "$destination/COPYING" "$pkgdir/usr/share/licenses/$pkgname/$project-COPYING"
  done
  install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"
  install -Dm644 data/gamepads/NOTICE.txt "$pkgdir/usr/share/licenses/$pkgname/gamepads-NOTICE.txt"
}
