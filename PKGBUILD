# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=jsonschema-rs
pkgname=python-$_name
pkgver=0.68.0
pkgrel=1
pkgdesc="A high-performance JSON Schema validator for Python."
arch=('x86_64' 'aarch64')
_repo='https://github.com/Stranger6667/jsonschema'
url="$_repo/tree/master/crates/${_name//-rs/-py}"
license=('MIT')
depends=('python'
         'libgcc'
         'glibc')
makedepends=('python-maturin'
             'python-build'
             'python-installer'
             'mold'
             'git')
checkdepends=('python-greenlet'
              'python-hypothesis'
              'python-pytest')
options=('!strip' 'lto')
source=("$_name::git+$_repo.git#tag=python-v$pkgver"
        "git+https://github.com/json-schema-org/JSON-Schema-Test-Suite#commit=b529d5f")
sha256sums=('ba26d017ffdd55870358a2cacb536a83fd3031dd6e6ec14e3d096cc1371a59cc'
            '9925b6ebe400e7cd8cc940ae8ba78d1b61c3e00b966ab1696e4e646362e2e3a7')

prepare() {
  cd "$_name"
  # Remove stale build artifacts
  git clean -dfx
  git submodule init crates/jsonschema/tests/suite
  git config submodule.testsuite.url "$srcdir"/JSON-Schema-Test-Suite
  git -c protocol.file.allow=always submodule update crates/jsonschema/tests/suite
  # Use the maturin version shipped by Arch
  sed -i '/^requires = /s/"maturin[<>=!~][^"]*"/"maturin"/' crates/${_name//-rs/-py}/pyproject.toml crates/${_name//-rs/-testsuite-pyo3}/pyproject.toml
}

build() {
  cd "$_name"
  export RUSTFLAGS="$RUSTFLAGS -Clink-arg=-fuse-ld=mold"
  export AWS_LC_SYS_NO_JITTER_ENTROPY=1
  python -m build --wheel --no-isolation crates/${_name//-rs/-py}
  python -m build --wheel --no-isolation crates/${_name//-rs/-testsuite-pyo3}
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "$_name"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer crates/${_name//-rs/-py}/dist/*.whl
  test-env/bin/python -m installer crates/${_name//-rs/-testsuite-pyo3}/dist/*.whl
  test-env/bin/python -P -m pytest "${pytest_options[@]}" crates/${_name//-rs/-py}/tests-py
}

package() {
  cd "$_name"
  python -m installer --destdir="$pkgdir" crates/${_name//-rs/-py}/dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
