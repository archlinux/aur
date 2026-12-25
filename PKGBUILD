# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=sigstore-models
pkgname=python-$_name
pkgver=0.0.8
pkgrel=1
pkgdesc="Pydantic based models for Sigstore's protobuf specifications."
arch=('any')
url="https://github.com/astral-sh/$_name"
license=('MIT')
depends=('python'
         'python-pydantic'
         'python-typing_extensions')
makedepends=('python-uv-build'
             'python-build'
             'python-installer')
checkdepends=('python-pytest')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('0057b4c1a8aa3b97e8e1525412b0ba660faf6271f9a5d7ad7c6168d2335d224f')

prepare() {
  cd "$_name-$pkgver"
  # Use the uv_build version shipped by Arch
  sed -i '/^requires = /s/"uv_build *[<>=!~][^"]*"/"uv_build"/' pyproject.toml
}

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "$_name-$pkgver"
  PYTHONPATH=src pytest "${pytest_options[@]}" test
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
