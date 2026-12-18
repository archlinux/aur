# Maintainer : fft
# Contributor : pianoslum <pianoslum@mailbox.org>
# Contributor : Florent H. CARRÉ<colundrum@users.noreply.github.com>

pkgname=gprof2dot
pkgver=2026.12.05
pkgrel=1
pkgdesc='A Python script to convert the output from many profilers into a dot graph.'
arch=('any')
url="https://github.com/jrfonseca/${pkgname}/"
license=('LGPL-3.0-only')
depends=('python' 'graphviz')
makedepends=('python-build' 'python-installer' 'python-setuptools')
provides=(gprof2dot)
source=("${url}/archive/refs/tags/${pkgver}.tar.gz")
b2sums=('56a7bf341402dd8a6ea742c74b44ae43769380d0d6e2951111583087274944e2d626adf379f2c38cda850f7351a520b7f8d088f9c982b1caaf455828c8befc49')

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
}
