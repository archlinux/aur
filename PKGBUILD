# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgname=python-micropie
pkgver=0.33
pkgrel=1
pkgdesc='An ultra micro ASGI web framework'
url="https://patx.github.io/micropie/"
arch=('any')
license=('BSD-3-Clause')
depends=(
  'python'
  'python-jinja'
  'python-orjson'
  'python-python-multipart'
)
makedepends=(
  'git'
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
# checkdepends=(
#   'python-pytest'
# )
source=("git+https://github.com/patx/micropie.git#tag=v$pkgver")
sha256sums=('a4e4a6d27b559bde83bdcd7223960c01bdd1439709bed2c28672e87f8107b210')

prepare() {
    cd "micropie"

    sed -i -e 's|requires = \[.*\]|requires = \[\"flit_core\"]|g' "./pyproject.toml"
}

build() {
    cd "micropie"

    python -m build --wheel --no-isolation
}

# check() {
#     cd "micropie"
#
#     pytest pytest --dist no -n 0 -s -v ./tests.py
# }

package() {
    cd "micropie"

    python -m installer --destdir="${pkgdir}" dist/*.whl

    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
