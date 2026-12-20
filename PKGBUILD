# Maintainer: Michael Schubert <mschu.dev at gmail> github.com/mschubert/PKGBUILDs
# Contributor: Philipp A. <flying-sheep@web.de>
# Contributor: Kyle Meyer <kyle@kyleam.com>
pkgname=snakemake
pkgver=9.27.2
pkgrel=1
pkgdesc='Python-based language and execution environment for GNU Make-like workflows'
arch=(any)
url='https://snakemake.readthedocs.io'
depends=(
    python-immutables
    python-configargparse
    python-connection_pool
    python-docutils
    python-gitpython
    python-humanfriendly
    'python-jinja>=1:3.0' 'python-jinja<1:4.0'
    python-jsonschema
    jupyter-nbformat
    python-packaging
    python-platformdirs
    python-psutil
    'python-pulp>=2.3.1'
    python-yaml
    python-referencing
    'python-requests>=2.8.1' 'python-requests<3.0'
    python-tenacity
    'python-smart_open>=4.0'
    'python-snakemake-interface-common>=1.20.1'
    'python-snakemake-interface-executor-plugins>=9.3.2'
    'python-snakemake-interface-logger-plugins>=1.1.0'
    'python-snakemake-interface-storage-plugins>=4.4.1'
    'python-snakemake-interface-report-plugins>=1.2.0'
    'python-snakemake-interface-scheduler-plugins>=2.0.0'
    python-tabulate
    python-throttler
    python-wrapt
    'python-yte>=1.5.5' 'python-yte<2.0'
    'python-dpath>=2.1.6' 'python-dpath<3.0.0'
    'python-conda-inject>=1.3.1' 'python-conda-inject<2.0'
    'python-sqlmodel>=0.0.37'
)
makedepends=(python-setuptools python-build python-installer python-wheel python-setuptools-scm)
# Remote storage is provided by plugins from https://snakemake.github.io/snakemake-plugin-catalog/
optdepends=('python-pygments: For report generation')
license=(MIT)
source=("https://files.pythonhosted.org/packages/source/${pkgname::1}/$pkgname/$pkgname-$pkgver.tar.gz")
sha256sums=('e2e1f0b38530d3a71534eabeed09b3be8904f2e5c84d50011f87b53c75b88a8f')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
#   local pyver=$(python -c 'import sys; print("{}.{}".format(*sys.version_info[:2]))')
#   install -d "$pkgdir/etc/bash_completion.d"
#   PYTHONPATH="$pkgdir/usr/lib/python$pyver/site-packages:$PYTHONPATH" \
#       "$pkgdir/usr/bin/snakemake" --bash-completion >"$pkgdir/etc/bash_completion.d/snakemake"
}
