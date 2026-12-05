# Maintainer: Zhenyu Tan <614106917 at qq dot com>
pkgname=aurora-dict-bin
pkgver=3.0.0
pkgrel=1
pkgdesc='A calm, fast Chinese-English desktop dictionary'
arch=('x86_64')
url='https://github.com/theonegis/Aurora-Dict'
license=('PolyForm-Noncommercial-1.0.0' 'MIT')
depends=(
  'alsa-lib'
  'fontconfig'
  'freetype2'
  'glibc'
  'libgcc'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
  'vulkan-icd-loader'
  'espeak-ng'
  'xdg-utils'
  'xdg-desktop-portal'
  'xdg-desktop-portal-gtk'
  'hicolor-icon-theme'
)
makedepends=('libarchive')
provides=('aurora-dict')
conflicts=('aurora-dict')
options=('!strip' '!debug' '!emptydirs')
_deb_asset='aurora-dict_3.0.0_linux_amd64.deb'
source=('AURORA-DICT-LICENSE.txt')
sha256sums=('84f8adbb7d79d37dfb02b4f99fd7ec842a3df3cf63ab332b2697a0b386f52570')
source_x86_64=("${_deb_asset}::https://github.com/theonegis/Aurora-Dict/releases/download/v3.0.0/aurora-dict_3.0.0_linux_amd64.deb")
sha256sums_x86_64=('1abb3a26db68c0e6e025a9af3e7d7c981a46d8533e2b448558bc31f407075818')
noextract=("${_deb_asset}")

package() {
  local deb_contents="$srcdir/deb-contents"
  local data_archive

  rm -rf "$deb_contents"
  mkdir -p "$deb_contents"
  bsdtar --no-same-owner -xf "$srcdir/${_deb_asset}" -C "$deb_contents"
  data_archive=$(find "$deb_contents" -maxdepth 1 -type f -name 'data.tar.*' -print -quit)
  [[ -n "$data_archive" ]] || {
    echo 'Could not find data.tar.* inside the Debian package.' >&2
    return 1
  }
  bsdtar --no-same-owner -xf "$data_archive" -C "$pkgdir"

  install -Dm644 "$srcdir/AURORA-DICT-LICENSE.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/AURORA-DICT-LICENSE.txt"

  local ecdict_license
  ecdict_license=$(find "$pkgdir" -type f -name 'ECDICT-LICENSE.txt' -print -quit)
  [[ -n "$ecdict_license" ]] || {
    echo 'Could not find the bundled ECDICT license.' >&2
    return 1
  }
  install -Dm644 "$ecdict_license" "$pkgdir/usr/share/licenses/$pkgname/ECDICT-LICENSE.txt"
}
