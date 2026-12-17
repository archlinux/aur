# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=dash-git
pkgver=0.5.13.6.r0.g0a896bf
pkgrel=1
pkgdesc="A POSIX compliant shell that aims to be as small as possible"
arch=('i686' 'x86_64')
url="http://gondor.apana.org.au/~herbert/dash/"
license=('BSD-3-Clause')
depends=('glibc' libedit.so)
makedepends=('git' 'libedit')
provides=("dash=$pkgver" 'sh')
conflicts=('dash')
install=dash.install
source=("git+https://git.kernel.org/pub/scm/utils/dash/dash.git")
sha256sums=('SKIP')


pkgver() {
  cd "dash"

  _tag=$(git tag -l --sort -v:refname | grep -E '^v?[0-9\.]+$' | head -n1)
  _rev=$(git rev-list --count "$_tag"..HEAD)
  _hash=$(git rev-parse --short HEAD)
  printf "%s.r%s.g%s" "$_tag" "$_rev" "$_hash" | sed 's/^v//'
}

build() {
  cd "dash"

  ./autogen.sh
  ./configure \
    --prefix="/usr" \
    --enable-fnmatch \
    --with-libedit

  make
}

package() {
  cd "dash"

  make DESTDIR="$pkgdir" install
  install -Dm644 "COPYING" -t "$pkgdir/usr/share/licenses/dash"
}
