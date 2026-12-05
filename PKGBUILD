# Maintainer: calmcrow <calmcrow@outlook.com>
#
# ============================================================
#  winghexexplorer2-bin - Upstream pre-built release repackaging
# ============================================================
#  Installs the official Arch package published by the upstream
#  project in its GitHub Releases, with bundled runtime libraries
#  removed so system (Arch) libraries are used instead.
#
#  - Upstream: https://github.com/Wing-summer/WingHexExplorer2
#
#  The upstream CI builds against a fixed Qt 6.10.0 and bundles the
#  whole runtime (Qt, ICU, OpenSSL, libffi ...) into its packages so
#  they work on any Linux distribution. On Arch that duplicates what
#  the system already provides, so package() drops those copies and
#  keeps only the application's own libWingPlugin.so.

pkgname=winghexexplorer2-bin
pkgver=3.0.0rc1
pkgrel=1
pkgdesc='A free, powerful, cross-platform hex editor (upstream pre-built binary)'
url='https://github.com/Wing-summer/WingHexExplorer2'
arch=('x86_64')
license=('AGPL-3.0-only')
depends=('qt6-base' 'qt6-svg' 'qt6-tools')
conflicts=('winghexexplorer2' 'winghexexplorer2-git')
provides=('winghexexplorer2')
options=('!strip')

_pkgver="${pkgver/rc/-rc}"
_asset="WingHexExplorer2-${_pkgver}-linux-x86_64.pkg.tar.zst"
source=("$_asset::https://github.com/Wing-summer/WingHexExplorer2/releases/download/v${_pkgver}/$_asset")
sha256sums=('06d81e39acef727f613c052deb0db1734606f9b7145f8fae0745b70f410ab54b')

package() {
  # Unpack the upstream Arch package, dropping its pacman metadata so
  # this package owns every installed file.
  bsdtar --exclude='.PKGINFO' --exclude='.MTREE' --exclude='.BUILDINFO' \
    -xf "$srcdir/$_asset" -C "$pkgdir"

  local _libdir="$pkgdir/usr/lib/winghexexplorer2/lib"

  # Drop the bundled generic runtime: Qt modules, ICU, OpenSSL and
  # libffi. The system versions are used via the normal dynamic
  # linker search path (no qt.conf / LD_LIBRARY_PATH override).
  rm -f "$_libdir"/libQt6*.so* "$_libdir"/libicu*.so* \
    "$_libdir"/libcrypto.so.* "$_libdir"/libffi.so.*
  rm -rf "$pkgdir/usr/lib/winghexexplorer2/plugins" \
    "$pkgdir/usr/lib/winghexexplorer2/bin/qt.conf"
}
