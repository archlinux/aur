# Maintainer: Dusan Borovcanin <borovcanindusan1@gmail.com>

# The release's own tarballs, repackaged; `rn-launcher` builds the same tag
# from source. Plain `rn` on the AUR is an unrelated file renamer that also
# installs /usr/bin/rn, hence the name and the conflict.
#
# packaging/aur/publish.sh rewrites pkgver, pkgrel and the checksums.

pkgname=rn-launcher-bin
_pkgname=rn
pkgver=1.0.0
pkgrel=1
pkgdesc="A small launcher for sway and other wlroots compositors (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://github.com/dborovcanin/rn"
license=('Apache-2.0')
# The libraries readelf -d lists, and wl-clipboard for the clipboard history.
depends=('cairo' 'glib2' 'glibc' 'graphene' 'gtk4' 'gtk4-layer-shell' 'libgcc'
  'pango' 'wl-clipboard')
optdepends=(
  'xdg-utils: open files and links'
  'curl: weather and favicons'
  'libnotify: reminders, and notifications when a script fails'
  'foot: default terminal for files and folders'
)
# The release profile already strips.
options=('!strip' '!debug')
provides=("rn-launcher=$pkgver")
conflicts=('rn-launcher' 'rn' 'rn-bin')
source_x86_64=("$url/releases/download/v$pkgver/rn-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/rn-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('43d0dcac9596a5da911cd6882edf4d033a34ebdea6a20670c903ce48c5705e1f')
sha256sums_aarch64=('0bceb8c08df2ad0a744d8a0e1e150bb62979f3a6d98c13e2a7e2a137b319450c')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -d "$pkgdir/usr"
  cp -r --no-preserve=ownership bin share "$pkgdir/usr/"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir/usr/share/doc/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/"
}
