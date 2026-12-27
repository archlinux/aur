# Maintainer: Rikka <ayasa0520@gmail.com>
pkgname=waydroid-helper
pkgver=0.3.6
pkgrel=1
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
_casilda=a1b4de68907073c92b66ce1f810f94ade698f546
_libmanette=f04d4ebaac8043dc54570769f441ef421ba7042a
source=(
  "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
  "casilda-$_casilda.tar.gz::$_upstream/casilda/archive/$_casilda.tar.gz"
  "libmanette-$_libmanette.tar.gz::$_upstream/libmanette/archive/$_libmanette.tar.gz"
)
sha256sums=(
  'caea9d5cf7e1fb7aaebb7381eae5bbbe1b1ca43a8fd5864fe26649395bee9083'
  'af3b9482f6d9864374bb05a73720ec238315046f41df808fa67f8f9b02faa892'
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
