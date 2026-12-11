# Maintainer: Dory <dory@dory.moe>

pkgname=animecheck-git
pkgver=r98.e87a977
pkgrel=2
pkgdesc="Commandline CRC32, MD5 and eD2k-based hashing script also capable of reading and creating SFV and MD5 checksum files and generating eD2k links."
arch=('any')
url="https://github.com/OmegaPhil/animecheck"
license=('GPL-3.0-only')
depends=('python')
makedepends=('git')
provides=('animecheck')
conflicts=('animecheck')
source=('git+https://github.com/OmegaPhil/animecheck.git')
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/animecheck"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
  cd "$srcdir/animecheck"
  install -Dm755 animecheck.py "$pkgdir/usr/bin/animecheck.py"
}
