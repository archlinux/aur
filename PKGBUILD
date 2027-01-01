# Maintainer: George Tsiamasiotis <george+aur@tsiamasiotis.gr>

_pkgname='pyTooling'
pkgname=python-${_pkgname@L}
pkgver=10.13.0
pkgrel=1
pkgdesc="A collection of arbitrary useful classes, decorators, meta-classes and exceptions"
arch=(any)
url="https://pytooling.github.io/pyTooling"
license=('Apache-2.0')
depends=(
  'python'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
)
checkdepends=(
  'git'
  'python-aiohttp'
  'python-colorama'
  'python-docutils'
  'python-jsonschema'
  'python-matplotlib'
  'python-plotly'
  'python-pytest'
  'python-pytest-xdist'
  'python-requests'
  'python-ruamel-yaml'
  'python-trove-classifiers'
  'python-xmlschema'
)
optdepends=(
  'python-aiohttp: PyPI queries'
  'python-packaging: PyPI queries'
  'python-requests: PyPI queries'
  'python-setuptools: setup.py helpers'
  'python-colorama: colored output'
  'python-argcomplete: shell completion'
  'python-ruamel-yaml: YAML files'
  'python-idna: internationalized domain names'
  'python-jsonschema: JSON validation'
  'python-matplotlib: static plots'
  'python-plotly: interactive plots'
  'python-pytest: pytest plugins'
)

source=("$pkgname-$pkgver.tar.gz::https://github.com/pyTooling/$_pkgname/archive/v$pkgver.tar.gz")
sha256sums=('0bc877aaaa5690ab07f58af99633b4bae66922c5e5a797d8861860f7273fc167')

build() {
  cd "$_pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_pkgname-$pkgver"

  local disabled=(
    # Stress tests, take an unreasonable amount of time for an AUR package
    'Graph/Layout/Corpus.py::Invariants::test_Merged_300'
    'Graph/Layout/Corpus.py::Invariants::test_Random_300'

    # Slow queries to pypi.org
    'Dependency/Python.py::PyPI::test_SphinxReports'
    'Dependency/Python.py::PyPI::test_pyTooling'
    'Dependency/Python.py::PyPI::test_pyVersioning'
    'Dependency/Python.py::ReleaseDetails::test_EachReleaseGetsItsOwnRequirements'
  )

  pytest tests/unit -n auto --dist worksteal "${disabled[@]/#/--deselect=tests/unit/}"
}

package() {
  cd "$_pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
