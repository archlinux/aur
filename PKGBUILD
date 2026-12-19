# Maintainer: KADHIRAVANEG <https://github.com/KADHIRAVANEG>
# Source checksum matches the signed candidate from run 50237374024; verify the PyPI upload before AUR submission.
pkgname=ignoredebt
pkgver=0.2.0a1
pkgrel=1
pkgdesc='Review Trivy vulnerability ignore rules against declared scan evidence'
arch=('any')
url='https://github.com/KADHIRAVANEG/ignoredebt'
license=('Apache-2.0')
depends=('python' 'python-typer' 'python-ruamel-yaml' 'python-packageurl-python')
makedepends=('python-build' 'python-installer' 'python-hatchling' 'python-wheel')
checkdepends=('python-pytest')
source=("https://files.pythonhosted.org/packages/source/i/ignoredebt/ignoredebt-${pkgver}.tar.gz")
sha256sums=('02b5366ea426e1aa25819b684a1f97fc7d5b126e7a1351c25e532eaaa9ada215')

build() {
  cd "${srcdir}/ignoredebt-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${srcdir}/ignoredebt-${pkgver}"
  PYTHONPATH=src python -m pytest -q
}

package() {
  cd "${srcdir}/ignoredebt-${pkgver}"
  python -m installer --destdir="${pkgdir}" --prefix=/usr dist/*.whl
}
