# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=deepskystacker-bin
_pkgname=deepskystacker
pkgver=6.3.0
pkgrel=2
pkgdesc='Register and stack deep sky astrophotography images (prebuilt)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/DSSP'
# DeepSkyStacker is BSD-3-Clause; the bundled Qt libraries are LGPL-3.0-only
license=('BSD-3-Clause' 'LGPL-3.0-only')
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
# Portable build of the upstream release with the same tag, laid out as usr/
source=("DeepSkyStacker-$pkgver-linux-x86_64-usr.tar.gz::$url/releases/download/$pkgver/DeepSkyStacker-$pkgver-linux-x86_64-usr.tar.gz")
sha256sums=('a0f01e44fbac3d6d60bb69e0191a9c7ff808de4c22399962b79c6e17fdef06e0')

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
}
