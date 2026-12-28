# Maintainer : Nicolas Perrin <booloki@lokizone.net>
# Contributor: Chris Clonch <chris at theclonchs dot com>
# Contributor: Nathan Owe <ndowens04 at gmail>
# Contributor: Chris Allison <daemon@cca.me.uk>

pkgname=ccextractor
pkgver=0.96.6
pkgrel=2
pkgdesc="A closed captions and teletext subtitles extractor for media file."
arch=('x86_64')
url="https://www.ccextractor.org"
license=('GPL')
depends=('libgcc' 'libstdc++' 'libgomp' 'ffmpeg' 'gpac' 'tesseract')
makedepends=('clang' 'ffmpeg' 'gpac' 'rust')
source=(
  https://github.com/CCExtractor/ccextractor/releases/download/v$pkgver/ccextractor.$pkgver.tar.gz
)
sha512sums=('e953ba6d3884270c53535398160303a36ab0f9b4753322380eb32dc1301ad0d5e76e4cee0bd6739f02569cc5fbc6631c24a9525a4e6004648f112e31300c11d1')

build() {
  cd "$srcdir/$pkgname/linux"
  ./build_hardsubx
}

package() {
  cd "$srcdir/$pkgname/linux"
  install -Dm755 "$pkgname" "$pkgdir/usr/bin/$pkgname"
}

# vim:set ts=2 sw=2 et:
