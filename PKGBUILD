# Maintainer: taotieren <admin@taotieren.com>
# Contributor: enihcam <enihcam@archlinux.us>

pkgname=python-json-repair
_name=${pkgname#python-}
pkgver=0.64.11
pkgrel=1
pkgdesc="A package to repair broken json strings"
provides=(${pkgname})
conflicts=(${pkgname})
arch=('any')
url="https://github.com/mangiucugna/json_repair"
_pydeps=(
    jsonschema
    pydantic
)
depends=(
    'python'
    "${_pydeps[@]/#/python-}"
)
makedepends=(
    git
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
checkdepends=(
    python-coverage
    python-flask
    python-flask-cors
    python-pytest
    python-pytest-benchmark
    python-pytest-mypy
)
optdepends=()
license=('MIT')
source=("${_name}::git+${url}.git#tag=v$pkgver")
sha256sums=('bf6c9e38e14ac80e348fdb6106d8839c40ff5828259fd197abd6b48359f863b9')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
}

build() {
    cd "${srcdir}/${_name}"
    python -m build --wheel --no-isolation
}

check() {
	cd "${srcdir}/${_name}"
	
    export PYTHONPATH="${srcdir}/${_name}/src${PYTHONPATH:+:${PYTHONPATH}}"
	pytest -x
}

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -vDm0644 *.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
    install -vDm0644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
