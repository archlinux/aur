# Maintainer: Bipin Kumar <kbipinkumar@pm.me>

pkgname=qtl-seq2
_name=QTL-seq
pkgver=2.3.0
pkgrel=1
provides=('qtl-seq')
conflicts=('qtl-seq')
pkgdesc='Pipeline for bulk segregant analysis v2. https://doi.org/10.7717/peerj.13170'
arch=('x86_64')
url="https://github.com/YuSugihara/QTL-seq"
license=('GPL-3.0-only')
depends=(
         'bwa'
         'samtools'
         'snpeff'
         'bcftools'
         'trimmomatic'
         'python-matplotlib'
         'python-numpy'
         'python-pandas'
         'python-seaborn')
optdepends=('mutmap2: identify causative mutations responsible for phenotype')
makedepends=(
            'python-setuptools'
            'cython'
            'python-setuptools-scm'
            )
options=(!emptydirs)
source=($_name-$pkgver.tar.gz::"https://github.com/YuSugihara/QTL-seq/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('faa4a7c09238701d5dfe4b57c237c904d49519570ffce12c93b9229c1b4ca229')

build() {
  cd "$srcdir/$_name-$pkgver"
  python setup.py build
}

package() {
  cd "$srcdir/$_name-$pkgver"
  python setup.py install --root="$pkgdir/" --optimize=1 --skip-build
}
