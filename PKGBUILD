# Maintainer: Dusan Borovcanin <borovcanindusan1@gmail.com>

# The release's own tarballs, repackaged; `rn-launcher` builds the same tag
# from source. Plain `rn` on the AUR is an unrelated file renamer that also
# installs /usr/bin/rn, hence the name and the conflict.
#
# packaging/aur/publish.sh rewrites pkgver, pkgrel and the checksums.

pkgname=rn-launcher-bin
_pkgname=rn
pkgver=0.7.0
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
sha256sums_x86_64=('86d503072a3d2210aa22db9b6d064b647d428054271cfe17e3d2151b7468f345')
sha256sums_aarch64=('bf7499bbffd5a51f43728de190f57224d1e4a3dfd83a5d2b0235f27306dc6652')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -d "$pkgdir/usr"
  cp -r --no-preserve=ownership bin share "$pkgdir/usr/"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir/usr/share/doc/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/"
}
