# Maintainer: Dory <dory@dory.moe>

pkgname=unlinkmkv-git
pkgver=r80.06e17ac
pkgrel=1
pkgdesc="Merges ordered chapters / segmented MKVs back into a single file."
arch=('any')
url="https://github.com/gnoling/UnlinkMKV"
license=('MIT')
depends=(
  'perl'
  'mkvtoolnix-cli'
  'perl-xml-libxml'
  'perl-log-log4perl'
  'perl-string-crc32'
  'perl-ipc-run3'
  'perl-file-which'
  'ffmpeg'
  'perl-json'
)
makedepends=('git')
provides=('unlinkmkv')
conflicts=('unlinkmkv')
source=('git+https://github.com/gnoling/UnlinkMKV.git')
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/UnlinkMKV"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
  cd "$srcdir/UnlinkMKV"
  install -Dm755 unlinkmkv "$pkgdir/usr/bin/unlinkmkv"
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
