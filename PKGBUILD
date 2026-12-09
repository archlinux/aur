# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=cramfs-tools-git
pkgver=2.2.r4.ga95eecb
pkgrel=1
pkgdesc="Tools to create a cramfs filesystem image"
arch=('i686' 'x86_64')
url="https://github.com/npitre/cramfs-tools"
license=('GPL-2.0-or-later')
depends=('glibc' libz.so)
makedepends=('git' 'zlib')
provides=("cramfs-tools=$pkgver")
conflicts=('cramfs-tools')
source=("git+https://github.com/npitre/cramfs-tools.git")
sha256sums=('SKIP')


pkgver() {
  cd "cramfs-tools"

  _tag=$(git tag -l --sort -v:refname | grep -E '^v?[0-9\.]+$' | head -n1)
  _rev=$(git rev-list --count "$_tag"..HEAD)
  _hash=$(git rev-parse --short HEAD)
  printf "%s.r%s.g%s" "$_tag" "$_rev" "$_hash" | sed 's/^v//'
}

build() {
  cd "cramfs-tools"

  make
}

package() {
  cd "cramfs-tools"

  install -Dm755 {cramfsck,mkcramfs} -t "$pkgdir/usr/bin"
  install -Dm644 "README" -t "$pkgdir/usr/share/doc/cramfs-tools"
}
