# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname='source-highlight-git'
pkgver=3.1.9.r20.g894cacd
pkgrel=1
pkgdesc="Convert source code to syntax highlighted document"
arch=('i686' 'x86_64')
url="https://www.gnu.org/software/src-highlite/"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++')
makedepends=('git' 'boost' 'ctags')
optdepends=('lesspipe: src-hilite-lesspipe.sh'
            'sh')
provides=("source-highlight=$pkgver" 'libsource-highlight.so')
conflicts=('source-highlight')
options=('staticlibs')
source=("git+https://git.savannah.gnu.org/git/src-highlite.git")
sha256sums=('SKIP')


pkgver() {
  cd "src-highlite"

  _tag=$(git tag -l --sort -v:refname | grep -E '^rel_[0-9_]+$' | head -n1)
  _rev=$(git rev-list --count "$_tag"..HEAD)
  _hash=$(git rev-parse --short HEAD)
  printf "%s.r%s.g%s" "$_tag" "$_rev" "$_hash" | sed 's/^rel_//;s/_/./g'
}

build() {
  cd "src-highlite"

  autoreconf -fi
  ./configure \
    --prefix="/usr" \
    --sysconfdir="/etc" \
    --with-bash-completion="/usr/share/bash-completion/completions"

  make
}

check() {
  cd "src-highlite"

  #make check
}

package() {
  cd "src-highlite"

  make DESTDIR="$pkgdir" install

  # PKGBUILD syntax highlighting
  echo -e "\npkgbuild = sh.lang" >> "$pkgdir/usr/share/source-highlight/lang.map"
}
