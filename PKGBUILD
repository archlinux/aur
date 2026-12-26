# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-bddl
pkgver=3.7.0
pkgrel=1
pkgdesc="Behavior Domain Definition Language for household simulation tasks"
arch=('any')
url="https://github.com/StanfordVL/BEHAVIOR-1K"
license=('MIT')
depends=(python python-pandas python-pytest python-numpy python-networkx python-jupytext python-future python-nltk)
makedepends=(python-build python-installer python-wheel python-setuptools)
_commit=ab3f65e8788fe5f6abaf4d78dd8940447a6f79d3
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('5a1326d91189ea8130cdd5e13ba2bb4021ba55f82396fe5aaebd9df44b93abd5')

build() {
  cd "BEHAVIOR-1K-ab3f65e8788fe5f6abaf4d78dd8940447a6f79d3/bddl"
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" "BEHAVIOR-1K-ab3f65e8788fe5f6abaf4d78dd8940447a6f79d3/bddl"/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
from bddl.parsing import parse_domain, parse_problem
domain, _, _, _, predicates=parse_domain('omnigibson')
assert predicates
name, objects, initial, goals=parse_problem('assembling_gift_baskets',0,domain)
assert name and objects and initial and goals
PY
}

package() {
  cd "BEHAVIOR-1K-ab3f65e8788fe5f6abaf4d78dd8940447a6f79d3/bddl"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
