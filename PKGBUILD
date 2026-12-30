pkgname=revbayes-mpi
_pkgname=revbayes
pkgver=1.4.2
pkgrel=3
pkgdesc="Bayesian Phylogenetic Inference Using Graphical Models and an Interactive Model-Specification Language https://doi.org/10.1093/sysbio/syw021"
arch=(x86_64)
url="https://github.com/revbayes/revbayes"
license=(GPL3)
depends=('libgcc' 'libstdc++' 'boost-libs' 'openlibm' 'openmpi')
makedepends=('boost' 'meson' 'ninja' 'cmake' 'git')
conflicts=('lrzsz' 'revbayes-mpi')
provides=('revbayes')
options=(!lto)
source=("git+$url.git#tag=v$pkgver"
	"rb.patch")
md5sums=('8958eedc8907cd15934699503b7252a1'
         'f5af0159704f049f8269584883bcaa80')

prepare() {
  cd $srcdir/$_pkgname
  git submodule update --init --recursive
  ./projects/meson/generate.sh
}

build() {
  cd $srcdir/$_pkgname
  arch-meson build \
  --buildtype      release \
  -Dmpi=true
  ninja -C build
}

package() {
  cd $srcdir/$_pkgname
  DESTDIR="${pkgdir}" ninja -C build install
}
