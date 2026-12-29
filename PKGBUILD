# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=ag-ui-protocol
pkgname=python-$_name
pkgver=1.0.1
pkgrel=1
pkgdesc="Python SDK for the Agent-User Interaction (AG-UI) Protocol."
arch=('any')
_repo="https://github.com/ag-ui-protocol/ag-ui"
url="$_repo/tree/main/sdks/python"
license=('MIT')
depends=('python'
         'python-pydantic')
makedepends=('python-uv-build'
             'python-build'
             'python-installer')
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/$_name@$pkgver.tar.gz")
sha256sums=('a62e36430c0f901233312277aafa9d2e5f7f20394334554e48c26a2ae682ba5f')

prepare() {
  cd "${_name//-protocol/}-$_name-$pkgver/sdks/python"
  # Accept the uv_build version shipped by Arch
  sed -i '/^requires = /s/"uv_build *[<>=!~][^"]*"/"uv_build<1.0"/' pyproject.toml
}

build() {
  cd "${_name//-protocol/}-$_name-$pkgver/sdks/python"
  python -m build --wheel --no-isolation
}

check() {
  cd "${_name//-protocol/}-$_name-$pkgver/sdks/python"
  local pytest_options=(
    -vv
  )
  python -m unittest discover "${pytest_options[@]}" tests
}

package() {
  cd "${_name//-protocol/}-$_name-$pkgver/sdks/python"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
