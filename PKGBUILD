# Maintainer: legit{biz} research <research at legitbiz dot xyz>
pkgname=python-cve-hunt
_name=cve_hunt
pkgver=0.3.0
pkgrel=1
pkgdesc="Vulnerability research workbench: target radar, scanners, reachability, disclosure reports"
arch=('any')
url="https://github.com/legitbizXYZ/cve-hunt"
license=('MIT')
depends=('python' 'python-textual')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=('python-yaml: YAML rule packs'
            'git: patch diffing and github fetches'
            'docker: hunt lab reproduction environments'
            'semgrep: cross-line dataflow rules')
provides=('cve-hunt')
source=("https://files.pythonhosted.org/packages/source/c/cve-hunt/$_name-$pkgver.tar.gz")
sha256sums=('90d3b410f2cd3652d0ea233438da2615825b0c5c25f0970a43c4a8a6d4a617c7')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
