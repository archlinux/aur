# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-kicadsmartnote
_name=${pkgname#python-}
pkgver=0.5.1
pkgrel=1
pkgdesc="Parametric engineering calculation and rich-text annotation widget system for KiCad 9/10"
provides=(${pkgname})
conflicts=(${pkgname})
arch=('any')
url="https://github.com/KK0571/KiCadSmartNote"
_pydeps=(
    pint
    sexpdata # AUR
    watchdog
)
depends=(
    pyside6
    'python'
    "${_pydeps[@]/#/python-}"
)
makedepends=(
    git
    'python-hatchling'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
checkdepends=(
    python-pytest
    qt6-webengine
)
optdepends=(
    'kicad: Electronic schematic and printed circuit board (PCB) design tools'
)
license=('MIT')
source=("${_name}::git+${url}.git#tag=v$pkgver")
sha256sums=('5712fa857763154801b35bd94a47320549e9b16b6a8f62d4d4b9c774ec96370a')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
}

build() {
    cd "${srcdir}/${_name}"
    python -m build --wheel --no-isolation
}

check() {
	cd "${srcdir}/${_name}"

    export PYTHONPATH="${srcdir}${PYTHONPATH:+:${PYTHONPATH}}"
    export QT_QPA_PLATFORM=offscreen
    pytest -x 
}

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -vDm0644 *.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
    install -vDm0644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
