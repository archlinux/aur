# Maintainer: Chris Severance aur.severach aATt spamgourmet dott com
# From camlpdf
# Contributor: oliver < a t >  first . in-berlin . de
# From cpdf-bin
# Contributor: 2ion <dev@2ion.de>

# TODO: Build smpdf when the sources become available.
# TODO: Is smpdf still needed? I don't see it in the binaries>2.2.1
# TODO: Remove conflicts when cpdf-bin is fixed

# cpdf-bin
# TODO: Change conflicts and provides
# TODO: provies=$pkgver
# TODO: Add depends camlpdf

set -u
_pkgname='cpdf'
pkgname="${_pkgname}"
pkgver='2.9.4'
pkgrel=1
pkgdesc='manipulate PDF files including merge, encrypt, decrypt, scale, crop, rotate, bookmarks, stamp, logos, page numbers'
arch=('x86_64' 'i686')
#url='http://community.coherentpdf.com'
url='https://www.coherentpdf.com/'
license=('AGPL-3.0-or-later')
depends=('glibc' "camlpdf>=${pkgver}")
makedepends=('ocaml' 'ocaml-findlib')
#conflicts=('cpdf-bin') # temporary
options=('!makeflags' 'staticlibs' '!debug')

_srcfile="v${pkgver}"
_srcdir="${_pkgname}-source-${_srcfile#v}"; _srcdirname="${_srcdir}"

_giturl="https://github.com/johnwhitington/${_pkgname}-source"
#_verwatch=("${_giturl}/releases.atom" "\s\+<title>v\([^<]\+\)</title>.*" 'f') # RSS
source=(
  "${_srcdirname}.tar.gz::${_giturl}/archive/${_srcfile}.tar.gz"
)
if [ "$(vercmp "${pkgver}" '2.1.1')" -le 0 ]; then # need smpdf
  pkgdesc="${pkgdesc//##/cpdf and smpdf}"
  # https://github.com/coherentgraphics/cpdf-binaries/commits/master
  declare -gA _binhashes=(
    [2.1.1]='17372d86935f7541ae0bc7ff0b9eebb721af0cb0'
    #[2.2]='8e308f25a329e6ac3728a69afdc1ef531a24767c'
    #[2.3]='0ae87ebc9f077ae95a40abdba761b135424d01e8'
  )
  _binver="${pkgver}"; _binhash="${_binhashes[${_binver}]}"; unset _binhashes
  #_srcdirmast="${_pkgname}-binaries-master"; _srcmastname="${_srcdirmast}"
  _srcdirmast="${_pkgname}-binaries-${_binhash}"; _srcmastname="${_pkgname}-binaries-${_binver}"
  unset _binhash _binver

  source+=("${_srcmastname}.tar.gz::https://github.com/coherentgraphics/cpdf-binaries/archive/${_srcdirmast##*-}.tar.gz")
  unset _srcmastname
else
  pkgdesc="${pkgdesc//##/cpdf}"
fi
unset _srcfile _srcdirname
md5sums=('15e0f5a13ce2ad9d9af923abe0daac05')
sha256sums=('36a218cc5c2117b02d7315855c028f65dcca4f40befa9e65685bdeeeaa577424')

_pkgver_disabled() {
  local -; set -u
  cd "${_srcdir}"
  git describe --long | sed -e 's:^v::g' -e 's/\([^-]*-g\)/r\1/' -e 's/-/./g'
}

_setvars() {
  _OCAMLFIND_DESTDIR="${pkgdir}/$(ocamlfind printconf destdir)"
  _OCAMLFIND_LDCONF="${pkgdir}/$(ocamlfind printconf ldconf)"
}

build() {
  local -; set -u
  cd "${_srcdir}"

  local _OCAMLFIND_DESTDIR _OCAMLFIND_LDCONF; _setvars
  make -s OCAMLFIND_DESTDIR="${_OCAMLFIND_DESTDIR}"
  set +u; msg2 'A broken make, fixed by running it again.'; set -u
  make -s OCAMLFIND_DESTDIR="${_OCAMLFIND_DESTDIR}"
}

package() {
  local -; set -u
  cd "${_srcdir}"

  local _OCAMLFIND_DESTDIR _OCAMLFIND_LDCONF; _setvars
  install -d "${_OCAMLFIND_DESTDIR}"
  make -s install -d OCAMLFIND_DESTDIR="${_OCAMLFIND_DESTDIR}" OCAMLFIND_LDCONF="${_OCAMLFIND_LDCONF}"

  if [ ! -z "${_srcdirmast:-}" ]; then
    declare -A _arch=([i686]='Linux32' [x86_64]='Linux64')
    install -Dpm755 "${srcdir}/${_srcdirmast}/LosslessPDFCompressor/${_arch[${CARCH}]}/smpdf" -t "${pkgdir}/usr/bin/"
    install -Dpm644 "${srcdir}/${_srcdirmast}/LosslessPDFCompressor/smpdfmanual.pdf" -t "${pkgdir}/usr/share/doc/${_pkgname}/"
    install -Dpm644 "${srcdir}/${_srcdirmast}/LICENSE" -t "${pkgdir}/usr/share/licenses/${_pkgname}/"
  fi

  install -Dpm755 'cpdf' -t "${pkgdir}/usr/bin/"
  install -Dpm644 'cpdf.1' -t "${pkgdir}/usr/share/man/man1/"
  sed -e "s:cpdfmanual.pdf:/usr/share/doc/${_pkgname}/&:g" -i "${pkgdir}/usr/share/man/man1/cpdf.1"
  install -Dpm644 'cpdfmanual.pdf' -t "${pkgdir}/usr/share/doc/${_pkgname}/"
}
set +u
