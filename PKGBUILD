# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=aws-bedrock-token-generator
pkgname=python-$_name
pkgver=1.1.0
pkgrel=1
pkgdesc='A lightweight library for generating short-term bearer tokens for AWS Bedrock API authentication.'
arch=('any')
url="https://github.com/aws/$_name-python"
license=('Apache-2.0')
depends=('python'
         'python-botocore')
makedepends=('python-setuptools'
             'python-wheel'
             'python-setuptools-scm'
             'python-build'
             'python-installer')
checkdepends=('python-pytest')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('111b152b9422cdd6341b802cd474fb4b2bbc0a62ef595ec19da985e593cba816')

prepare() {
  cd "$_name-python-$pkgver"
  # Use the setuptools version shipped by Arch
  sed -i '/^requires = /s/"setuptools[<>=!~][^"]*"/"setuptools"/' pyproject.toml
  # Use the setuptools-scm version shipped by Arch
  sed -i '/^requires = /s/"setuptools_scm\[toml\][<>=!~][^"]*"/"setuptools_scm[toml]"/' pyproject.toml
}

build() {
  cd "$_name-python-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "$_name-python-$pkgver"
  PYTHONPATH="$PWD" pytest "${pytest_options[@]}" tests
}

package() {
  cd "$_name-python-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
