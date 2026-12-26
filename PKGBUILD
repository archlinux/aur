# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=hypothesis-jsonschema
pkgname=python-$_name
pkgver=0.23.2
pkgrel=1
pkgdesc='Generate test data from JSON schemata with Hypothesis'
arch=('any')
url="https://github.com/Zac-HD/$_name"
license=('MPL-2.0')
depends=('python'
         'python-hypothesis'
         'python-jsonschema')
makedepends=('python-setuptools'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pytest-xdist'
              'python-fqdn'
              'python-idna'
              'python-isoduration'
              'python-jsonpointer'
              'python-rfc3339-validator'
              'python-rfc3987'
              'python-uri-template'
              'python-webcolors')
_commit=3c1fe8f50ce9621e275485c5648a127c0812362e
source=("$_name-$pkgver.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('0c81d237eaed09684cda4ecf91ff542501922698e246f9f0f536f16ff8ea4c76')

build() {
  cd "$_name-$_commit"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
    --override-ini="addopts="
    -Werror
    --tb=short
    -n auto
  )
  cd "$_name-$_commit"
  PYTHONPATH=src pytest "${pytest_options[@]}" tests
}

package() {
  cd "$_name-$_commit"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
