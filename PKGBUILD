# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-drissionpage-git
_name=${pkgname%-git}
_name=${_name#python-}
pkgver=4.1.1.2.r122.g9bbf7bd
pkgrel=1
pkgdesc="Python based web automation tool. It can control the browser and send and receive data packets"
provides=(${pkgname%-git})
conflicts=(${pkgname%-git})
arch=('any')
url="https://gitcode.com/g1879/DrissionPage"
_pydeps=(
    lxml
    requests
    cssselect
    drissionget # AUR
    drissionrecord # AUR
    websocket-client
    click
    tldextract
    psutil
    ftfy # AUR
    numpy
    opencv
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
optdepends=()
license=('LicenseRef-custom')
options=(!debug)
source=("${_name}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${_name}"
  (
    set -o pipefail
    git describe --long --tag --abbrev=7 2>/dev/null | sed 's/^v//g;s/\([^-]*-g\)/r\1/;s/-/./g' ||
      printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  )
}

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
    install -vDm644 *.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
    install -vDm644 LICENSE* -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
