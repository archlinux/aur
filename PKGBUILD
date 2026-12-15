# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-pywidevine
_name=${pkgname#python-}
pkgver=1.8.0
pkgrel=1
pkgdesc="Python implementation of Google's Widevine DRM CDM (Content Decryption Module)"
provides=(${pkgname})
conflicts=(${pkgname})
arch=('any')
url="https://github.com/devine-dl/pywidevine"
_pydeps=(
    aiohttp
    construct
    protobuf
    pymp4 # AUR
    pycryptodome
    click
    requests
    unidecode
    yaml
)
depends=(
    'python'
    "${_pydeps[@]/#/python-}"
)
makedepends=(
    git
    'python-poetry'
    'python-hatchling'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
optdepends=()
license=('GPL-3.0-only')
source=("${_name}::git+${url}.git#tag=v$pkgver")
sha256sums=('fabd682ec240ddf9cec99ac9f6ad413df5dc525dd0a95983a20ca2103be09b1e')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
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
