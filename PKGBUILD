# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-apeye
_name=${pkgname#python-}
pkgver=1.5.0
pkgrel=1
pkgdesc="Handy tools for working with URLs and APIs"
provides=(${pkgname})
conflicts=(${pkgname})
arch=('any')
url="https://apeye.readthedocs.io/"
depends=(
  'python'
  'python-apeye-core'
  'python-cachecontrol'
  'python-domdf-python-tools'
  'python-platformdirs'
  'python-requests'
  'python-ruamel-yaml'
  'python-yaml'
)
makedepends=(
    git
    'python-build'
    'python-flit-core'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
optdepends=(
  'python-lockfile: rate limiting'
)
license=('MIT')
source=("${_name}::git+https://github.com/domdfcoding/apeye.git#tag=v$pkgver")
sha512sums=('c0c930725f2a1aba256bed900199dd02bd661b1de0a94b0553e538c14023778a42153380d6776dd525b9f3626860def5f73b1628ec39f4503884a019153ca076')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
    cd "${srcdir}/${_name}"
    sed -i 's|flit-core<4|flit-core<5|' pyproject.toml
}

build() {
    cd "${srcdir}/${_name}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
