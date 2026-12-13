# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=(
  'python-nab'
  'python-nab-candidates'
  'python-nab-index'
  'python-nab-markersets'
  'python-nab-project'
  'python-nab-provider'
  'python-nab-resolver'
)
pkgbase=python-nab
_name=${pkgbase#python-}
pkgver=0.0.33
pkgrel=1
pkgdesc="PubGrub-based dependency resolver for Python packages."
arch=('any')
url="https://github.com/notatallshaw/nab"
license=('MIT')
makedepends=(
  'python-build'
  'python-hatchling'
  'python-installer'
  'python-wheel'
)
source=("${_name}-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d12ac259e00cd1222541c31439c4d2455239367b0cb19b017ac0ca7d2ab012d9')

build() {
  cd "${_name}-$pkgver"
  python -m build --wheel --no-isolation

  _modules=(
    "${_name}-candidates"
    "${_name}-index"
    "${_name}-markersets"
    "${_name}-project"
    "${_name}-provider"
    "${_name}-resolver"
  )
  for _module in ${_modules[*]}; do
    pushd "${_module}"
    python -m build --wheel --no-isolation
    popd
  done
}

package_python-nab() {
  depends=(
    'python-nab-candidates'
    'python-nab-index'
    'python-nab-markersets'
    'python-packaging'
    'python-nab-project'
    'python-nab-provider'
    'python-nab-resolver'
    'python-tomli'
  )

  cd "${_name}-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

package_python-nab-candidates() {
  pkgdesc="Choose compatible Python package files using metadata from your installer"
  depends=(
    'python-nab-resolver'
    'python-packaging'
  )

   cd "${_name}-$pkgver/${pkgname#python-}"
   python -m installer --destdir="$pkgdir" dist/*.whl

   install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

package_python-nab-index() {
  pkgdesc="PyPI Simple-API client and on-disk cache for nab"
  depends=('python-packaging')
  optdepends=(
    'python-httpx: Alternative HTTP backend'
    'python-httpx2: Alternative HTTP backend'
    'python-urllib3: Default HTTP backend'
  )

  cd "${_name}-$pkgver/${pkgname#python-}"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

package_python-nab-markersets() {
  pkgdesc="PEP 508 marker algebra: markers as sets of environments"
  depends=('python-packaging')

  cd "${_name}-$pkgver/${pkgname#python-}"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

package_python-nab-project() {
  pkgdesc="Python project resolution, lockfiles and downloads for nab"
  depends=(
    'python-nab-candidates'
    'python-nab-index'
    'python-installer'
    'python-nab-markersets'
    'python-packaging'
    'python-nab-provider'
    'python-pyproject-hooks'
    'python-nab-resolver'
    'python-tomli'
    'python-urllib3'
  )
  conflicts=('python-nab-python')

  cd "${_name}-$pkgver/${pkgname#python-}"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

package_python-nab-provider() {
  pkgdesc="Python package rules and candidate selection for nab"
  depends=(
    'python-nab-candidates'
    'python-nab-index'
    'python-nab-markersets'
    'python-nab-resolver'
    'python-packaging'
  )
  conflicts=('python-nab-python')

  cd "${_name}-$pkgver/${pkgname#python-}"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

package_python-nab-resolver() {
  pkgdesc="Generic PubGrub dependency-resolver core"
  depends=('python')

  cd "${_name}-$pkgver/${pkgname#python-}"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
