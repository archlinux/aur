# Maintainer: Dusan Borovcanin <borovcanindusan1@gmail.com>

# The release's own tarballs, repackaged; `rn-launcher` builds the same tag
# from source. Plain `rn` on the AUR is an unrelated file renamer that also
# installs /usr/bin/rn, hence the name and the conflict.
#
# packaging/aur/publish.sh rewrites pkgver, pkgrel and the checksums.

pkgname=rn-launcher-bin
_pkgname=rn
pkgver=0.8.0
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
sha256sums_x86_64=('9fc9b8678736d31c969e23c67799b5d08abb8a63b1d52acab1486fb5a819fa35')
sha256sums_aarch64=('3b4eece4f3df02f5445106ea0b21335beb0aa31c158da5d9d4d741a673a3f6f0')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -d "$pkgdir/usr"
  cp -r --no-preserve=ownership bin share "$pkgdir/usr/"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir/usr/share/doc/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/"
}
