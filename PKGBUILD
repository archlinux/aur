pkgname=generax
_pkgname=GeneRax
pkgver=2.1.3
pkgrel=6
arch=('x86_64')
url="https://github.com/BenoitMorel/GeneRax"
pkgdesc="A Tool for Species-Tree-Aware Maximum Likelihood-Based Gene  Family Tree Inference under Gene Duplication, Transfer, and Loss https://doi.org/10.1093/molbev/msaa141"
depends=('libgcc' 'libstdc++' 'gmp')
makedepends=('cmake' 'make' 'gcc' 'openmpi'  'bison' 'flex' 'git')
license=('AGPL')
source=("git+$url.git#tag=$pkgver")
md5sums=('0234c8f2728f4e1d6ec0f6afa0fb025c')

prepare(){
  cd $_pkgname
  # The pinned coraxlib commit is also available from its GitHub mirror.
  git config submodule.ext/coraxlib.url https://github.com/Exelixis-Lab/coraxlib.git
  git submodule update --init
  git -C ext/GeneRaxCore config submodule.ext/coraxlib.url https://github.com/Exelixis-Lab/coraxlib.git
  git submodule update --init --recursive
}

build() {
  cd $_pkgname
  mkdir -p build && cd build
  cmake -DCMAKE_POLICY_VERSION_MINIMUM=3.5 ..
  make
}

package() {
  cd $_pkgname
  cd build/bin
for bin in $(ls)
do
	install -Dm 755 $bin $pkgdir/usr/bin/$bin
done
}
