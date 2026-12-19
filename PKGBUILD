# Run updpkgsums after the release exists: the checksums below are placeholders.
pkgname=musicorderer-bin
pkgver=1.1.0
pkgrel=1
pkgdesc='Rename music files to match official track listings from MusicBrainz (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/decbr/MusicOrderer'
license=('GPL-3.0-only')
provides=("musicorderer=$pkgver")
conflicts=('musicorderer')
source_x86_64=("$url/releases/download/v$pkgver/musicorderer_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/musicorderer_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('3cd977406a3d755c6dfea098f695d11a55fa7efdcaf2ca80c72082c9ec941a09')
sha256sums_aarch64=('1e4633b9d83c675688a6063968a25c8103babcf8d041560e79f7486325bfda21')

package() {
  cd musicorderer_"$pkgver"_linux_*/
  install -Dm755 -t "$pkgdir/usr/bin" musicorderer mbfind
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md
}
