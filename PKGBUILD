# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-pyfreeproxy-git
_name=${pkgname%-git}
_name=${_name#python-}
pkgver=r3292.2ca3896
pkgrel=1
pkgdesc="Collecting free proxies from internet"
provides=(${pkgname%-git})
conflicts=(${pkgname%-git})
arch=('any')
url="https://github.com/CharlesPikachu/freeproxy"
_pydeps=(
    requests
    beautifulsoup4
    fake-useragent
    prettytable
    lxml
    platformdirs
    drissionpage # AUR
    json-repair
    tqdm
    quickjs-ng # AUR
    pycountry
    # brotli
    typing_extensions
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
license=('Apache-2.0')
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
