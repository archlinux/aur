# Maintainer: malacology
# Contributor: Christian Krause ("wookietreiber") <kizkizzbangbang@googlemail.com>

pkgname=phylobayes
pkgver=4.1c
pkgrel=6
pkgdesc="phylogenetic reconstruction using infinite mixtures. https://doi.org/10.1093/molbev/msh112"
arch=('i686' 'x86_64')
url="https://github.com/bayesiancook/phylobayes"
license=('unknow')
conflicts=('phylobayes-mpi')
depends=('libgcc' 'libstdc++')
source=("https://codeload.github.com/bayesiancook/phylobayes/tar.gz/refs/tags/v${pkgver}")
md5sums=('2c53452f6bd2d6d846b3baccd7d8556e')

build() {
  cd $srcdir/${pkgname}-${pkgver}/sources

  make
}

package() {
  cd $srcdir/${pkgname}-${pkgver}/data

  mkdir -p $pkgdir/usr/bin $pkgdir/usr/share/licenses/$pkgname

  find -mindepth 1 -maxdepth 1 -type f -printf '%P\n' | while read file ; do
    cp $file $pkgdir/usr/bin
  done

  echo 'unknown' > $pkgdir/usr/share/licenses/$pkgname/LICENSE
}
