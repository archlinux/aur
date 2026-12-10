# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

pkgname="epson-pc-fax2"
pkgver=1.0.1
pkgrel=1
pkgdesc="Epson PC-FAX driver 2 used with CUPS"
arch=(
  'x86_64'
)
url="https://download.ebz.epson.net/man/linux/pc-fax2_e.html"
license=(
  'custom:Epson End User Software License Agreement'
)
depends=(
  'cups'
  'ghostscript'
  'glibc'
  'libcups'
)
makedepends=(
  'curl'
)
source_x86_64=(
  "https://download-center.epson.com/f/module/2340f8a3-ecfc-41c8-800e-fd9f034cdb0d/${pkgname}-${pkgver}x86_64.deb"
)
noextract=(
  "${source_x86_64[@]##*/}"
)
sha256sums_x86_64=('b0b61be055c2c68e5c7b8319bc6b314d0e137df228a7aef83397d4a9a5aeca0c')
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
}

package() {
  local source_array="source_${CARCH}[0]"
  local source_url="${!source_array}"
  local source_artifact="${source_url##*/}"

  cd "${srcdir}/${source_artifact%.deb}"
  find . -type f -name '*.ppd' -execdir \
    install -vDm644 "{}" "${pkgdir}/usr/share/cups/model/${pkgname}/{}" \;

  cd "opt/epson/${pkgname}"
  find "bin" -maxdepth 1 -type f -exec \
    install -vDm755 "{}" "${pkgdir}/usr/{}" \;
  
  install -vd "${pkgdir}/usr/lib/cups/backend"
  cp -vaT --no-preserve=ownership "bin/backend" "${pkgdir}/usr/lib/cups/backend"

  cd "doc"
  install -vDm644 "NEWS"          "${pkgdir}/usr/share/doc/${pkgname}/NEWS"
  install -vDm644 "README"        "${pkgdir}/usr/share/doc/${pkgname}/README"
  install -vDm644 "COPYING.EPSON" "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
}
