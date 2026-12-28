# Maintainer:  Chris Severance aur.severach aATt spamgourmet dott com
# Contributor: Balló György <ballogyor+arch at gmail dot com>
# Contributor: Doug Newgard <scimmia at archlinux dot info>
# Contributor: Jesse Spangenberger <azulephoenix@gmail.com>

set -u
pkgname=notepadqq
pkgver=2.1.1.r25.g37652c5e
pkgrel=1
pkgdesc='Notepad++ like text editor for Linux'
arch=('x86_64')
arch+=('i686')
#url='http://notepadqq.altervista.org/wp/'
url='https://notepadqq.com'
license=('GPL-3.0-or-later')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libstdc++' 'qt6-5compat' 'qt6-base' 'qt6-svg' 'qt6-webchannel' 'qt6-webengine' 'uchardet')
depends+=('bash')
#depends+=('desktop-file-utils')
depends+=('nodejs')
#depends+=('qt5-webkit') # It is required though namcap can't find any reference. notepadqq loads without webkit but crashes when you start editing
makedepends=('cmake' 'git' 'qt6-tools' 'qt6-websockets')
#optdepends=('mathjax2: Math rendering')
options=('!emptydirs' '!debug')
#options+=('!strip')
provides=("notepadqq=${pkgver%%.r*}")
conflicts=('notepadqq') # 'notepadqq-bin' 'notepadqq-common' 'notepadqq-src'
#install="${pkgname}.install"
source=("git+https://github.com/notepadqq/notepadqq.git#tag=v${pkgver}")
md5sums=('a8c2a9e7e9a59fbc28ae79314fb2ab3b')
sha256sums=('8c6f45910a946591eb48861627c5d3513649a8ef1a2824c6700bd1c60cb91872')

_srcdir="${pkgname}"
pkgname+='-git'
_pkgver="${pkgver%%.r*}"
if [[ "${pkgname}" = *'-git' ]]; then
  source[0]="${source[0]%%\#*}"
  md5sums[0]='SKIP'
  sha256sums[0]='SKIP'
pkgver() {
  local -
  set -u
  cd "${_srcdir}"
  set -o pipefail
  if ! git describe --long | sed -e 's/^v//' -e 's/[^-]*-g/r&/' -e 's/-/./g'; then
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
  fi
}
elif [ "${_pkgver}" != "${pkgver}" ]; then
  source=("${source[@]/${pkgver}/${_pkgver}}")
pkgver() {
  local -
  set -u
  printf '%s\n' "${_pkgver}"
}
fi

build() {
  local -
  set -u
  local pkgname="${_srcdir}"
if [ ! -d 'build' ]; then
    local _cmake_options=(
        -B build
        -D CMAKE_BUILD_TYPE=Release
        -D CMAKE_INSTALL_PREFIX=/usr
        -D NQQ_BUILD_TESTS=OFF
        -S "${pkgname}"
    )
fi
    cmake "${_cmake_options[@]}"
    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build
}
set +u
