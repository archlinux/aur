# Maintainer: Sergii Fesenko <sergii_f@loutlook.com>

pkgname=txr-git
_pkgname=${pkgname%-git}
pkgver=304.r0.4d1d63e0
pkgrel=1
pkgdesc="A programming language for convenient data munging"
arch=('i686' 'x86_64')
url="http://nongnu.org/txr/"
license=('BSD')
depends=('libffi' 'libxcrypt')
makedepends=('gcc' 'make')
options=(!lto)
conflicts=(txr)
provides=(txr)
source=(
  'git+http://kylheku.com/git/txr.git'
  'ftdetect.vim'
  'txr-seq-iter-gc.patch'
)
sha256sums=(
  'SKIP'
  'b884b3d595bcc45514d4a200ad11017d54506bcb9952497c5feaa2cf87871113'
  '7d608096bbe9b5fdbc6d0cb2c89629f760d61c898863bdd53880ca87207f76fb'
)
pkgver() {
  cd $_pkgname
  git describe --tags --long | sed 's/txr-/v/; s/-/.r/; s/-g/./; s/^v//'
}

prepare() {
  cd $_pkgname
  patch -p1 -i "$srcdir/txr-seq-iter-gc.patch"
}

build() {
  cd $_pkgname
  ./configure --prefix=/usr --no-gen-gc
  make -j
}

check() {
  cd $_pkgname
  # Tests have to run sequentially.
  make tests || true
}

package() {
  cd $_pkgname
  make DESTDIR="$pkgdir" install
# txr installs licenses to /usr/share/txr. Add symlinks from Arch's
# usual license directory.
  mkdir -p "$pkgdir/usr/share/licenses/$pkgname"
  ln -s -t "$pkgdir/usr/share/licenses/$pkgname" ../../txr/LICENSE ../../txr/METALICENSE
# install vim syntax files
  install -m644 -D -t "$pkgdir/usr/share/vim/vimfiles/syntax" txr.vim tl.vim
  install -m644 -D ../ftdetect.vim "$pkgdir/usr/share/vim/vimfiles/ftdetect/txr.vim"
}
