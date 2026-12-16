# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-drissionget-git
_name=${pkgname%-git}
_name=${_name#python-}
pkgver=0.3.5.r49.g8130135
pkgrel=2
pkgdesc="A simple and easy-to-use multithreaded file download tool"
provides=(${pkgname%-git})
conflicts=(${pkgname%-git})
arch=('any')
url="https://gitcode.com/g1879/DrissionGet"
_pydeps=(
    requests
    drissionrecord # AUR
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
license=('BSD-3-Clause')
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
