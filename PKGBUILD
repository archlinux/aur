# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-musicdl-git
_name=${pkgname%-git}
_name=${_name#python-}
pkgver=r1204.e204b2e
pkgrel=1
pkgdesc="A lightweight music downloader written in pure python"
provides=(${pkgname%-git})
conflicts=(${pkgname%-git})
arch=('any')
url="https://github.com/CharlesPikachu/musicdl"
_pydeps=(
    click
    # json-repair
    prettytable
    pycryptodomex
    pycryptodome
    orjson
    requests
    cryptography
    fake-useragent
    pathvalidate
    rich
    emoji
    bleach
    beautifulsoup4
    aigpy # AUR
    av
    tabulate
    mutagen
    ytmusicapi
    m3u8
    pywidevine # AUR
    tinytag # AUR
    curl_cffi
    platformdirs
    # lxml
    pillow
    prompt_toolkit
    # nodejs-wheel # AUR
    # brotli
    filetype
    puremagic
    wcwidth
    # websocket-client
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
optdepends=(
    'n-m3u8dl-re: Cross-Platform, beautiful and powerful stream downloader for DASH/HLS'
)
license=('Apache-2.0')
options=(!debug)
source=("${_name}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${_name}"
  (
    set -o pipefail
    git describe --exclude=clitools --long --tag --abbrev=7 2>/dev/null | sed 's/^v//g;s/\([^-]*-g\)/r\1/;s/-/./g' ||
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
