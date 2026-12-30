# Maintainer: TheElevatedOne <adam.mlady@elevated.red>

pkgname=deepskystacker-bin
_pkgname=deepskystacker
pkgver=6.3.1
pkgrel=1
pkgdesc='Register and stack deep sky astrophotography images (prebuilt)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/DSSP'
# DeepSkyStacker is BSD-3-Clause; the bundled Qt libraries are LGPL-3.0-only and
# the bundled qt6ct theme plugin is BSD-2-Clause
license=('BSD-3-Clause' 'LGPL-3.0-only' 'BSD-2-Clause')
depends=(
  'e2fsprogs'
  'fontconfig'
  'freetype2'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libgpg-error'
  'libstdc++'
  'libx11'
  'libxcb'
  'wayland'
  'zlib'
)
optdepends=(
  'kchmviewer: show the built-in help'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# The tarball is stripped already and carries its own Qt in /usr/lib/deepskystacker
options=('!strip' '!debug')
# Portable build of the upstream release with the same tag, laid out as usr/.
# pkgrel is part of the local name: the asset is rebuilt for packaging fixes.
source=("DeepSkyStacker-$pkgver-$pkgrel-linux-x86_64-usr.tar.gz::$url/releases/download/$pkgver/DeepSkyStacker-$pkgver-linux-x86_64-usr.tar.gz")
sha256sums=('acaf1ed08c95212f35c3c2946fd54aeace2b8c050e517af8a11d2dc2260424ed')

package() {
  cp -a usr "$pkgdir/"
  # Releases up to 6.3.0 keep the copyright files of the bundled libraries in
  # doc directories named after Debian packages
  local doc="$pkgdir/usr/share/doc" dir
  mkdir -p "$doc/$_pkgname/bundled"
  for dir in "$doc"/*; do
    [[ ${dir##*/} == "$_pkgname" ]] || mv "$dir" "$doc/$_pkgname/bundled/"
  done
  install -Dm644 usr/share/licenses/deepskystacker/LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 "$doc/$_pkgname/bundled/qt6ct/copyright" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.qt6ct"
}
