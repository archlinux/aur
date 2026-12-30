# Maintainer: Guoyi ("malcology") <guoyizhang@malacology.net>
# Contributor: Guoyi ("malcology") <guoyizhang@malacology.net>

pkgname=raxml-ng
pkgver=2.0.4
pkgrel=1
pkgdesc="A phylogenetic tree inference tool which uses maximum-likelihood (ML) optimality criterion. https://doi.org/10.1093/bioinformatics/btz305"
url='https://github.com/amkozlov/raxml-ng'
arch=('x86_64')
license=('AGPL3')
depends=('libgcc' 'libstdc++')
makedepends=('bison' 'make' 'cmake' 'flex' 'gmp' 'gtest' 'git')
source=("git+https://github.com/amkozlov/raxml-ng.git#tag=${pkgver}")
sha256sums=('790fe97ff202ddfc02192dfd4b6d4dc0ed37e0398477f4280b03cdf39a2570d6')
provides=('raxml-ng')
conflicts=('raxml-ng-mpi')
prepare(){
  cd ${srcdir}/raxml-ng
  # Resolve GitHub-relative submodule URLs before makepkg's local clone does.
  git config submodule.libs/coraxlib.url https://github.com/Exelixis-Lab/coraxlib.git
  git submodule update --init --recursive
  sed -i "s@-std=c++11@-std=c++14@g" CMakeLists.txt
}
build(){
  cd "${srcdir}"/raxml-ng
  mkdir -p build
  cd build
  cmake ..
  make
}
package() {
  cd ${srcdir}/raxml-ng/bin
  install -Dm755 $pkgname "${pkgdir}/usr/bin/${pkgname}"
}
