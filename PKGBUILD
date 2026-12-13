# Maintainer: Bipin Kumar <kbipinkumar@pm.me>

pkgname=qtl-seq
_name=QTL-seq
pkgver=3.0.0
pkgrel=2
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
sha256sums=('a8d1049807b483fe93d6fec9307d8161c7729c823d9ac4552245c4cd2613940a')

build() {
  cd "$srcdir/$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
