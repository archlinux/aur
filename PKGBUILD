# Maintainer: Rikka <ayasa0520@gmail.com>
_pkgname=waydroid-helper
pkgname=${_pkgname}-git
pkgver=r317.bb1d16c
pkgrel=2
pkgdesc="GUI for Waydroid configuration, extensions, embedded windows and gamepad mapping"
# Casilda and libmanette are built as native shared libraries for the target architecture.
arch=('x86_64' 'aarch64')
_upstream=https://github.com/waydroid-helper
url="$_upstream/$_pkgname"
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
  'dbus' 'desktop-file-utils' 'gettext' 'git' 'glib2-devel' 'gobject-introspection'
  'meson>=1.8' 'ninja' 'systemd' 'wayland-protocols'
)
optdepends=('bindfs: shared folders support')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=(
  "$pkgname::git+$url.git"
  "$_pkgname-casilda::git+$_upstream/casilda.git"
  "$_pkgname-libmanette::git+$_upstream/libmanette.git"
)
sha256sums=('SKIP' 'SKIP' 'SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/$pkgname"
  local project subdir revision

  # The main repository pins both forks in its Meson wraps. Fetch those commits
  # from makepkg's local working copies so rebuilds follow changes to the pins
  # and Meson can configure both subprojects without network access.
  for project in casilda libmanette; do
    subdir="subprojects/$project"
    revision=$(git config --file "$subdir.wrap" --get wrap-git.revision)
    git init --quiet "$subdir"
    git -C "$subdir" fetch --quiet "$srcdir/$_pkgname-$project" "$revision"
    git -C "$subdir" checkout --quiet --detach FETCH_HEAD
  done
}

build() {
  arch-meson "$pkgname" build --libdir=lib \
    -Dembedded_window=enabled -Dgamepad=enabled
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir" --no-rebuild
  cd "$srcdir/$pkgname"

  # The launcher loads the fork's library and typelib from its private directory.
  # Use upstream's relocation script to avoid conflicting with system Casilda.
  sh packaging/obs/install-private-casilda.sh "$pkgdir" /usr/lib
  local project
  for project in casilda libmanette; do
    install -Dm644 "subprojects/$project/COPYING" "$pkgdir/usr/share/licenses/$pkgname/$project-COPYING"
  done
  install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"
  install -Dm644 data/gamepads/NOTICE.txt "$pkgdir/usr/share/licenses/$pkgname/gamepads-NOTICE.txt"
}
