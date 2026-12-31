# Maintainer: Guoyi Zhang <myname at malacology dot net>

pkgname=mpboot
pkgver=1.2
pkgrel=6
pkgdesc="Fast phylogenetic maximum parsimony tree inference and bootstrap approximation https://doi.org/10.1186/s12862-018-1131-3"
arch=(x86_64)
url="https://github.com/diepthihoang/mpboot"
license=('GPL2')
depends=('eigen' 'libgcc' 'libstdc++' 'zlib')
makedepends=('cmake' 'make' 'clang' 'git')
source=("git+$url.git#tag=v$pkgver")
md5sums=('d3a7958b23c6dc7de285423df79db809')

prepare() {
  cd "$srcdir/$pkgname"
  # hw is already a pllHardwareInfo pointer, not a stack-allocated struct.
  sed -i \
    -e 's/pll_probe_hardware (&hw)/pll_probe_hardware (hw)/' \
    -e 's/pll_probe_cpu (&hw)/pll_probe_cpu (hw)/' \
    pllrepo/src/hardware.c
}

build() {
  cd $pkgname
  mkdir -p build && cd build
  cmake -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DCMAKE_CXX_STANDARD=14 \
    -DCMAKE_CXX_STANDARD_REQUIRED=ON -DIQTREE_FLAGS=avx \
    -DCMAKE_C_COMPILER=clang -DCMAKE_CXX_COMPILER=clang++ ..
  make
}

package() {
  cd $pkgname/build 
  chmod +x $pkgname-avx
  install -Dm 755 $pkgname-avx ${pkgdir}/usr/bin/$pkgname
}
