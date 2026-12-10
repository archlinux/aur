# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_pkgname="epson-pc-fax"
pkgname="${_pkgname}-bin"
pkgver=1.1.3
pkgrel=1
pkgdesc="Epson PC-FAX driver used with CUPS"
arch=(
  'x86_64'
)
url="https://download.ebz.epson.net/man/linux/pc-fax_e.html"
license=(
  'custom:Epson End User Software License Agreement' # precompiled .a archives
  'LGPL-2.1-or-later' # CUPS driver
  'MIT' # .ppd file
)
depends=(
  'cups'
  'ghostscript'
  'glibc'
  'libcups'
  'libgcc'
  'libstdc++'
)
makedepends=(
  'curl'
  'gzip'
)
provides=(
  "${_pkgname}"
)
conflicts=(
  "${_pkgname}"
)
source_x86_64=(
  "https://download-center.epson.com/f/module/1a25877f-1e9d-4810-8cac-4b7a8f54782a/${_pkgname}_${pkgver}-1_amd64.deb"
)
noextract=(
  "${source_x86_64[@]##*/}"
)
sha256sums_x86_64=('f7cc6b146eb5f464843ea1fc77cd2a076c3dfa68f40029bf1601c746e9b8647d')
DLAGENTS=(
  'https::/usr/bin/curl -A "Mozilla" -qgb "" -fLC - --retry 3 --retry-delay 3 -o %o %u'
)

prepare() {
  local source_array="source_${CARCH}[0]"
  local source_url="${!source_array}"
  local source_artifact="${source_url##*/}"

  cd "${srcdir}"
  mkdir -p "${source_artifact%.deb}"
  bsdtar -xf "${source_artifact}" data.tar.*
  bsdtar -xzf data.tar.* --strip-components 1 -C "${srcdir}/${source_artifact%.deb}"
  rm -f data.tar.*

  cd "${source_artifact%.deb}"
  find . -type f -name '*.gz' -exec \
    gzip -fd "{}" \;

  cd "opt/${_pkgname}"
  find "ppds" -type f -name '*.ppd' -exec \
    sed -i "s|/opt/${_pkgname}/cups/lib/filter/pcfax_filter|pcfax_filter|g" "{}" +
}

package() {
  local source_array="source_${CARCH}[0]"
  local source_url="${!source_array}"
  local source_artifact="${source_url##*/}"

  cd "${srcdir}/${source_artifact%.deb}/opt/${_pkgname}"
  find "bin" -type f -exec \
    install -vDm755 "{}" "${pkgdir}/usr/{}" \;

  install -vd "${pkgdir}/usr/lib/cups"
  cp -vaT --no-preserve=ownership "cups/lib" "${pkgdir}/usr/lib/cups"

  find "ppds" -type f -name '*.ppd' -execdir \
    install -vDm644 "{}" "${pkgdir}/usr/share/cups/model/${_pkgname}/{}" \;

  cd "doc"
  install -vDm644 "AUTHORS"       "${pkgdir}/usr/share/doc/${_pkgname}/AUTHORS"
  # install -vDm644 "ChangeLog"     "${pkgdir}/usr/share/doc/${_pkgname}/CHANGELOG"
  install -vDm644 "NEWS"          "${pkgdir}/usr/share/doc/${_pkgname}/NEWS"
  install -vDm644 "README"        "${pkgdir}/usr/share/doc/${_pkgname}/README"
  # install -vDm644 "APPLE_LICENSE" "${pkgdir}/usr/share/licenses/${_pkgname}/COPYING.APPLE"
  install -vDm644 "COPYING.EPSON" "${pkgdir}/usr/share/licenses/${_pkgname}/COPYING.EPSON"
  install -vDm644 "COPYING.LIB"   "${pkgdir}/usr/share/licenses/${_pkgname}/COPYING.LIB"
}
