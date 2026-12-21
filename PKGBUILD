# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-pyimagedl-git
_name=${pkgname%-git}
_name=${_name#python-}
pkgver=r23.aaf1d07
pkgrel=1
pkgdesc="Search and download images from specific websites"
provides=(${pkgname%-git})
conflicts=(${pkgname%-git})
arch=('any')
url="https://github.com/CharlesPikachu/imagedl"
_pydeps=(
    requests
    rich
    pyfreeproxy # AUR
    fake-useragent
    beautifulsoup4
    lxml
    click
    json-repair # AUR
    prettytable
    platformdirs
    typing_extensions
    pathvalidate
    standard-imghdr
    curl_cffi
    primp
    cloudscraper
    filetype
    pillow
    drissionpage # AUR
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
