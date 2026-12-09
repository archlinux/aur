# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=(
  'python-nab'
  'python-nab-index'
  'python-nab-markersets'
  'python-nab-project'
  'python-nab-provider'
  'python-nab-resolver'
)
pkgbase=python-nab
_name=${pkgbase#python-}
pkgver=0.0.32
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
sha256sums=('4673e3e24d6d8f463a2398a2b2f45be0d73093714932e3dac47c880abdac5e4f')

build() {
  cd "${_name}-$pkgver"
  python -m build --wheel --no-isolation

  _modules=(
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
    'python-nab-index'
    'python-nab-markersets'
    'python-packaging'
    'python-nab-project'
    'python-nab-provider'
    'python-nab-resolver'
    'python-tomli'
    'python-typing_extensions'
  )

  cd "${_name}-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

package_python-nab-index() {
  pkgdesc="PyPI Simple-API client and on-disk cache for nab"
  depends=(
    'python-nab-provider'
    'python-nab-resolver'
    'python-packaging'
    'python-truststore'
    'python-typing_extensions'
    'python-urllib3'
  )
  optdepends=(
    'python-httpx: Alternative HTTP backend'
    'python-httpx2: Alternative HTTP backend'
  )

  cd "${_name}-$pkgver/${pkgname#python-}"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

package_python-nab-markersets() {
  pkgdesc="PEP 508 marker algebra: markers as sets of environments"
  depends=(
    'python-nab-resolver'
    'python-packaging'
  )

  cd "${_name}-$pkgver/${pkgname#python-}"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

package_python-nab-project() {
  pkgdesc="Python project resolution, lockfiles and downloads for nab"
  depends=(
    'python-build'
    'python-installer'
    'python-nab-index'
    'python-nab-markersets'
    'python-nab-provider'
    'python-nab-resolver'
    'python-packaging'
    'python-pyproject-hooks'
    'python-tomli'
    'python-typing_extensions'
  )
  conflicts=('python-nab-python')

  cd "${_name}-$pkgver/${pkgname#python-}"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

package_python-nab-provider() {
  pkgdesc="Python package rules and candidate selection for nab"
  depends=(
    'python-nab-markersets'
    'python-nab-resolver'
    'python-packaging'
    'python-typing_extensions'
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
