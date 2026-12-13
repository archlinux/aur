# Maintainer: Bipin Kumar <kbipinkumar@pm.me>

pkgname=mutmap
_name=MutMap
pkgver=3.0.0
pkgrel=2
pkgdesc='Pipeline to identify causative mutations responsible for a phenotype. https://doi.org/10.7717/peerj.13170'
arch=('any')
url="https://github.com/YuSugihara/MutMap"
license=('GPL-3.0-or-later')
depends=(
         'minibwa'
         'samtools'
         'bcftools'
         'htslib'
         'fastp'
         'python-matplotlib'
         'python-numpy'
         'python-pandas'
         )
optdepends=(
            'snpeff: legacy SnpEff variant annotation (-e/--snpEff)'
            )
makedepends=(
            'python-build'
            'python-installer'
            'python-setuptools'
            'python-wheel'
            )
options=(!emptydirs)
source=($_name-$pkgver.tar.gz::"https://github.com/YuSugihara/MutMap/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ceb8ed0fd334d8117a270b616164aeb3384ccf71de19a4839d3f980f03533261')

build() {
  cd "$srcdir/$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
