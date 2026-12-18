# Maintainer: Bipin Kumar <kbipinkumar@pm.me>

pkgname=qtl-seq
_name=QTL-seq
pkgver=3.0.1
pkgrel=1
pkgdesc='Pipeline for bulk segregant analysis. https://doi.org/10.7717/peerj.13170'
arch=('any')
url="https://github.com/YuSugihara/QTL-seq"
license=('GPL-3.0-or-later')
depends=(
         'minibwa'
         'fastp'
         'htslib'
         'samtools'
         'bcftools'
         'python-matplotlib'
         'python-numpy'
         'python-pandas')
optdepends=(
            'bwa: alternative read aligner'
            'mutmap: identify causative mutations responsible for phenotype'
            'snpeff: legacy variant annotation')
makedepends=(
            'python-build'
            'python-installer'
            'python-setuptools'
            'python-wheel'
            )
options=(!emptydirs)
source=($_name-$pkgver.tar.gz::"https://github.com/YuSugihara/QTL-seq/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('9ef447dec2801324bd63ba661fd044fd7c396dec8d096ea836c904213fa97934')

build() {
  cd "$srcdir/$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
