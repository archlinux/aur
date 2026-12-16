# Maintainer: Bipin Kumar <kbipinkumar@pm.me>
# Contributor: Evgeniy Alekseev <arcanis.arch at gmail dot com>
# Contributor: Stunts <f.pinamartins at gmail dot com>
# Contributor: damir <damir at archlinux dot org>

pkgname=python-biopython
_pkgname=biopython
pkgver=1.89
_pkgver="${pkgver//./}"
pkgrel=1
pkgdesc="Freely available Python tools for computational molecular biology"
arch=('x86_64')
url="http://www.biopython.org"
license=('LicenseRef-Biopython License')
makedepends=('python-setuptools' 'python-build' 'python-installer' 'python-wheel')
checkdepends=('python-scipy' 'python-rdflib' 'python-igraph' 'python-reportlab' 'python-networkx' 'python-mmtf' 'python-matplotlib' 'python-coverage')
depends=('python-numpy' 'glibc' 'python' 'python-scipy' 'python-pillow')
# optdepends from https://github.com/biopython/biopython?tab=readme-ov-file#optional-dependencies
optdepends=('python-mysql-connector: for BioSQL module'
            'python-reportlab: for graph generation'
            'python-networkx: for certain niche functions in Bio.Phylo module'
            'python-matplotlib: to plot phylogenetic trees.'
            'python-rdflib: CDAO parser under Bio.Phylo module'
           )
source=("https://github.com/biopython/biopython/archive/refs/tags/biopython-${_pkgver}.tar.gz"
       )
sha512sums=('cd45eb167996a60e3a29ed7e3ef59062e5f89cdab518a3484072e97762b88e91a31e400e13d150015457877b21fac1d7b8a5a15c0f19bdad734533b3719362f6')
options=(!debug)

build() {
  cd "${srcdir}/biopython-biopython-${_pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  local pyver=$(python -c 'import sys; print(*sys.version_info[:2], sep="")')
  cd "${srcdir}/biopython-biopython-${_pkgver}"
  PYTHONPATH="$PWD/build/lib.linux-${CARCH}-cpython-${pyver}" python Tests/run_tests.py --offline
}

package() {
  cd "${srcdir}/biopython-biopython-${_pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 "LICENSE.rst" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
