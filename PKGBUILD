# Maintainer: Dusan Borovcanin <borovcanindusan1@gmail.com>

# The release's own tarballs, repackaged; `rn-launcher` builds the same tag
# from source. Plain `rn` on the AUR is an unrelated file renamer that also
# installs /usr/bin/rn, hence the name and the conflict.
#
# packaging/aur/publish.sh rewrites pkgver, pkgrel and the checksums.

pkgname=rn-launcher-bin
_pkgname=rn
pkgver=0.3.0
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
  'libnotify: notifications when a script fails'
  'foot: default terminal for files and folders'
)
# The release profile already strips.
options=('!strip' '!debug')
provides=("rn-launcher=$pkgver")
conflicts=('rn-launcher' 'rn' 'rn-bin')
source_x86_64=("$url/releases/download/v$pkgver/rn-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/rn-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('f22ce5100bda279cf0793156de9dda8b8e8a8cc46d3ad4244dc8a6c99ad23fd7')
sha256sums_aarch64=('097eaad2c408b2ec26c88b8241f8ea9396f3b2905fda6ec611d71673906df217')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -d "$pkgdir/usr"
  cp -r --no-preserve=ownership bin share "$pkgdir/usr/"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir/usr/share/doc/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/"
}
