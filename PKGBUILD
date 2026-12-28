# Maintainer:  Chris Severance aur.severach aATt spamgourmet dott com
# Contributor: Anton Bazhenov <anton.bazhenov at gmail>
# Contributor: Kiko <kikocorsentino@gmail.com>
# Contributor: Stefan Husmann <stefan-husmann@t-online.de>

set -u
_pkgname='le'
pkgname="${_pkgname}-git"
pkgver=1.16.8.r46.g30ce8ee
pkgrel=1
pkgdesc='A text editor in memorial to Norton Editor with block and binary operations'
arch=('i686' 'x86_64')
#url='https://directory.fsf.org/wiki/Le_editor'
url="https://github.com/lavv17/${_pkgname}"
license=('GPL-3.0-or-later')
depends=('glibc' 'libstdc++' 'ncurses' 'bash' 'hicolor-icon-theme')
makedepends=('git')
options=('!debug')
#_verwatch=("${url}/releases" "${url#*github.com}/archive/v\(.*\)\.tar\.gz" 'l')
_srcdir="${_pkgname}-${pkgver}"
#source=("http://fossies.org/linux/misc/${_pkgname}-${pkgver}.tar.xz")
#source=("http://lav.yar.ru/download/le/${_pkgname}-${pkgver}.tar.gz")
source=(
  'git+https://https.git.savannah.gnu.org/git/gnulib.git/'
  "${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
)
md5sums=('SKIP'
         '94a24b344084324f07ab1a4fd3181fda')
sha256sums=('SKIP'
            '6c5a0e3bfbc522e57953f237269c1772283454fb6947f6257fde99d48ea9c3b1')

if [ "${pkgname%-git}" != "${pkgname}" ]; then # this is easily done with case
  unset _verwatch
  makedepends=('git')
  provides=("${_pkgname}=${pkgver%%.r*}")
  conflicts=("${_pkgname}")
  _srcdir="${_pkgname}"
  source=('git+https://https.git.savannah.gnu.org/git/gnulib.git/' "git+${url}.git")
  md5sums[0]='SKIP'
  md5sums[1]='SKIP'
  sha256sums[0]='SKIP'
  sha256sums[1]='SKIP'
pkgver() {
  local -
  set -u
  cd "${_srcdir}"
  #printf "%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)" | sed 's|-|.|g'
  git describe --long | sed -e 's:^v::g' -e 's/\([^-]*-g\)/r\1/' -e 's/-/./g'
}
fi

build() {
  local -
  set -u
  cd "${_srcdir}"
  if [ ! -s 'Makefile' ]; then
    if [ -s 'autogen.sh' ]; then
      #chmod 770 "${srcdir}/gnulib/gnulib-tool"
      PATH="$PATH:${srcdir}/gnulib" \
      ./autogen.sh --prefix='/usr' CXX='g++'
    else
      ./configure --prefix='/usr' CXX='g++'
    fi
  fi
  nice make -s
}

package() {
  local -
  set -u
  cd "${_srcdir}"
  make -j1 DESTDIR="${pkgdir}" install
}
set +u
