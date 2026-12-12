# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-pycapnp
_name=pycapnp
pkgver=2.3.0
pkgrel=1
pkgdesc="A cython wrapping of the C++ Cap'n Proto library"
url="https://github.com/capnproto/pycapnp"
license=(BSD-2-Clause)
arch=($CARCH)
depends=(
  glibc
  libgcc
  libstdc++
  python
  python-jinja
)
makedepends=(
  git
  capnproto
  pkgconf
  cython
  python-build
  python-installer
  python-pkgconfig
  python-setuptools
  python-wheel
)
checkdepends=(
  python-pytest
  python-pytest-asyncio
)
optdepends=()
source=("git+$url#tag=v$pkgver")
sha512sums=('143b96dc85f865c730edc60d947209b3aca4499e70f956f7a9a0d9a7d979ab304d2944312e3fb2afb6b26167385a4bc753b7c3ce66ba996ef26641cbd8f69973')

prepare() {
    git -C $_name clean -dfx
}

build() {
  cd $_name
  python -m build --wheel --no-isolation
}

check() {
  cd $_name
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -Pm pytest -k "not ssl" -v
}

package() {
  depends+=(
    capnproto libkj.so libkj-async.so libcapnpc.so libcapnp.so libcapnp-rpc.so
  )
  cd $_name
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE.md -t "$pkgdir"/usr/share/licenses/$pkgname/
}
