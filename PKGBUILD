# Maintainer: monsoon235 <29970829+monsoon235@users.noreply.github.com>
pkgname=macos-sequoia-fonts
pkgver=15.8.5
pkgrel=2
pkgdesc='Apple macOS Sequoia fonts from system directories, website-selected Font7, and official Apple Fonts'
arch=('any')
url='https://support.apple.com/en-us/120414'
license=('LicenseRef-Apple')
makedepends=('python' '7zip' 'libarchive' 'python-fonttools')
depends=('fontconfig')
install=macos_sequoia_fonts.install

# makepkg sets LANG=C while archiving; retain UTF-8 for non-ASCII font paths.
export LC_ALL=C.UTF-8

source=(
  'build_fonts.py'
  'NOTICE.txt'
  "${pkgname}-${pkgver}-SF-Pro.dmg::https://devimages-cdn.apple.com/design/resources/download/SF-Pro.dmg"
  "${pkgname}-${pkgver}-SF-Compact.dmg::https://devimages-cdn.apple.com/design/resources/download/SF-Compact.dmg"
  "${pkgname}-${pkgver}-SF-Mono.dmg::https://devimages-cdn.apple.com/design/resources/download/SF-Mono.dmg"
  "${pkgname}-${pkgver}-SF-Arabic.dmg::https://devimages-cdn.apple.com/design/resources/download/SF-Arabic.dmg"
  "${pkgname}-${pkgver}-SF-Armenian.dmg::https://devimages-cdn.apple.com/design/resources/download/SF-Armenian.dmg"
  "${pkgname}-${pkgver}-SF-Georgian.dmg::https://devimages-cdn.apple.com/design/resources/download/SF-Georgian.dmg"
  "${pkgname}-${pkgver}-SF-Hebrew.dmg::https://devimages-cdn.apple.com/design/resources/download/SF-Hebrew.dmg"
  "${pkgname}-${pkgver}-NY.dmg::https://devimages-cdn.apple.com/design/resources/download/NY.dmg"
)
noextract=(
  "${pkgname}-${pkgver}-SF-Pro.dmg"
  "${pkgname}-${pkgver}-SF-Compact.dmg"
  "${pkgname}-${pkgver}-SF-Mono.dmg"
  "${pkgname}-${pkgver}-SF-Arabic.dmg"
  "${pkgname}-${pkgver}-SF-Armenian.dmg"
  "${pkgname}-${pkgver}-SF-Georgian.dmg"
  "${pkgname}-${pkgver}-SF-Hebrew.dmg"
  "${pkgname}-${pkgver}-NY.dmg"
)
# Local files are pinned; Apple may replace the public font DMGs at their stable URLs.
sha256sums=(
  '49e8edb7f095e0f7689e5f72a468ad79da809ff96dd99c118d8e947f44351f79'
  'cca08fb1fa3b9097ad7d810c7533162b0673b563c60ae27fe3800a0b22c37999'
  'SKIP' 'SKIP' 'SKIP' 'SKIP' 'SKIP' 'SKIP' 'SKIP' 'SKIP'
)

build() {
  python -B "$srcdir/build_fonts.py" build "$srcdir"
}

package() {
  local install_root="$pkgdir/usr/share/fonts/macos-sequoia"
  install -d "$install_root" "$pkgdir/usr/share/doc/$pkgname" "$pkgdir/usr/share/licenses/$pkgname"
  cp -a "$srcdir/stage/." "$install_root/"
  python -B "$srcdir/build_fonts.py" fontconfig "$install_root" \
    "$pkgdir/etc/fonts/conf.d/90-macos-sequoia-internal.conf" "$srcdir/font7-dedup.tsv"
  cp -a "$srcdir/apple-font-licenses/." "$pkgdir/usr/share/licenses/$pkgname/"
  install -m 0644 "$srcdir/metadata/installed-downloadable-fonts.txt" "$srcdir/metadata/document-fonts.txt" \
    "$pkgdir/usr/share/doc/$pkgname/"
  install -m 0644 "$srcdir/NOTICE.txt" "$pkgdir/usr/share/licenses/$pkgname/NOTICE.txt"
  find "$install_root" -type d -exec chmod 0755 {} +
  find "$install_root" -type f -exec chmod 0644 {} +
}
