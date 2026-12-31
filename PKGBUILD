# Maintainer: Andres <andresdortiz@gmail.com>
pkgname=dreamdump-bin
pkgver=0.6.2
pkgrel=1
pkgdesc='Dump Sega Dreamcast GD-ROM discs'
arch=('i686' 'x86_64' 'aarch64')
url='https://codeberg.org/MoriGM/dreamdump'
license=('EPL-2.0')
provides=('dreamdump')
conflicts=('dreamdump' 'dreamdump-git')
# Upstream's static Go binary has DWARF that debugedit cannot rewrite.
options=('!strip' '!debug')
# Upstream release assets are named dreamdump-_linux_<goarch>.
source=(
  "dreamdump-$pkgver.tar.gz::https://codeberg.org/MoriGM/dreamdump/archive/$pkgver.tar.gz"
)
source_i686=("dreamdump-$pkgver-linux-386::https://codeberg.org/MoriGM/dreamdump/releases/download/$pkgver/dreamdump-_linux_386")
source_x86_64=("dreamdump-$pkgver-linux-amd64::https://codeberg.org/MoriGM/dreamdump/releases/download/$pkgver/dreamdump-_linux_amd64")
source_aarch64=("dreamdump-$pkgver-linux-arm64::https://codeberg.org/MoriGM/dreamdump/releases/download/$pkgver/dreamdump-_linux_arm64")
noextract=(
  "dreamdump-$pkgver-linux-386"
  "dreamdump-$pkgver-linux-amd64"
  "dreamdump-$pkgver-linux-arm64"
)
sha256sums=('284e249a82e3a405bbecda11eae6e1be9dca46ae9030ad0b5cc02bbd7bac7466')
sha256sums_i686=('e0ab31d59b3c7b6027d5d45b97b6ea45db5930b1848a502b0f4993de52800482')
sha256sums_x86_64=('23a8e05c86b359eedd919603404557bf762630ad08da36974715b3f3edd1909b')
sha256sums_aarch64=('4e285c891009ebc083c86e642939054b836789a7079429e129dd3553534515dd')

package() {
  local bins=("$srcdir/dreamdump-$pkgver-linux-"*)
  if (( ${#bins[@]} != 1 )) || [[ ! -f ${bins[0]} ]]; then
    printf 'Expected one upstream binary, found: %s\n' "${bins[*]}" >&2
    return 1
  fi

  install -Dm755 "${bins[0]}" "$pkgdir/usr/bin/dreamdump"
  install -Dm644 "$srcdir/dreamdump/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/dreamdump/DRIVES.csv" "$pkgdir/usr/share/doc/$pkgname/DRIVES.csv"
  install -Dm644 "$srcdir/dreamdump/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
