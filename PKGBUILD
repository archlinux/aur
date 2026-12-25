# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=cedarpy
pkgname=python-$_name
pkgver=4.12.3
pkgrel=1
pkgdesc='Python bindings for the Cedar Policy authorization engine.'
arch=('x86_64' 'aarch64')
url='https://github.com/k9securityio/cedar-py'
license=('Apache-2.0')
depends=('python'
         'glibc'
         'libgcc')
makedepends=('python-maturin'
             'python-build'
             'python-installer'
             'git')
checkdepends=('python-parameterized'
              'python-pytest')
source=("$_name::git+$url.git#tag=v$pkgver"
        "git+https://github.com/cedar-policy/cedar.git#commit=fdcbaed32bdb8c8d13e4eaf2b58db5555e9fb8c5"
        "git+https://github.com/cedar-policy/cedar-integration-tests.git#commit=6b4c3dcbeb31685d68f46e072d3ee73abb296d37")
sha256sums=('8216b93d463da9751068b5af3eeca2775dd3da3fb17710f9cc325fdff5854f7a'
            '4bd8f308f0d725359e28bb2705beebdc6d4b411cdf5f84299a41660fd52e354b'
            'cb40c6ce341cb5d7c12f37d64edc63d70745d803e438016cc27fad4bf24aa569')

prepare() {
  cd "$_name"
  # Remove stale build artifacts
  git clean -dfx
  git submodule init third_party/cedar third_party/cedar-integration-tests
  git config submodule.cedar.url "$srcdir"/cedar
  git config submodule.cedar-integration-tests.url "$srcdir"/cedar-integration-tests
  git -c protocol.file.allow=always submodule update third_party/cedar third_party/cedar-integration-tests
  # Use the maturin version shipped by Arch
  sed -i '/^requires = /s/"maturin[<>=!~][^"]*"/"maturin"/' pyproject.toml
}

build() {
  cd "$_name"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "$_name"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -P -m pytest "${pytest_options[@]}" tests/unit tests/integration/test_cedar_integration_tests.py
}

package() {
  cd "$_name"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
