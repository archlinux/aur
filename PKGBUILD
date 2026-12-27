# Maintainer:  Chris Severance aur.severach aATt spamgourmet dott com
# Contributor: Bill Pickett <pickett dot bill at gmail dot com>
# Contributor: Roman Konchits <admin at xan dot lt>
# Contributor: Hubert Maraszek <marach5 at gmail dot com>
# Contributor: schtroumpfette

set -u
pkgname='codeblocks-svn'
pkgver=25.03.r14109
pkgrel=1
pkgdesc='An open source and cross-platform C/C++ IDE'
arch=('i686' 'x86_64')
url='https://www.codeblocks.org'
license=('GPL-3.0-only')
depends=('glibc' 'libgcc' 'libstdc++' 'glib2' 'bash' 'gtk3' 'wxwidgets-gtk3' 'wxwidgets-common' 'zlib' 'bzip2' 'hicolor-icon-theme' 'hunspell' 'boost-libs')
depends+=('fontconfig' 'gdk-pixbuf2' 'cairo' 'at-spi2-core' 'harfbuzz' 'pango' 'libx11')
makedepends=('boost' 'subversion' 'zip')
provides=("codeblocks=${pkgver}")
conflicts=('codeblocks' 'codeblocks-svn-noplugins')
#install="${pkgname}.install"
options=('!libtool' '!debug')
source=('codeblocks-svn::svn://svn.code.sf.net/p/codeblocks/code/trunk')
sha256sums=('SKIP')

pkgver() {
  local -; set -u
  cd 'codeblocks-svn'
  local _ver="$(sed -n -e 's:^.\+ version \(.\+\)$:\1:p' 'README')" # $() trim trailing newline
  local _rev="$(svnversion | tr -d '[A-z]')"
  printf '%s.r%s' "${_ver}" "${_rev}"
}

build() {
  local -; set -u
  cd 'codeblocks-svn'
  if [ ! -s 'configure' ]; then # compatible with makepkg -e
    ./bootstrap
  fi
  if [ ! -s 'Makefile' ]; then
    WX_CONFIG_PATH='/usr/bin/wx-config' \
    ./configure --prefix='/usr' --with-contrib-plugins='all'
  fi
  local _nproc="$(nproc)"; _nproc=$((_nproc>8?8:_nproc))
  nice make -s -j"${_nproc}"
}

package() {
  local -; set -u
  cd 'codeblocks-svn'
  make DESTDIR="${pkgdir}" install
}
set +u
