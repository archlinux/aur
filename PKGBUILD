# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>
# Contributor: Arnas Udovičius <zordsdavini at gmail dot com>
# Contributor: Andre Klitzing <andre () incubo () de>

_model="201601w"
_name="$(echo "${_model}" | tr '[:upper:]' '[:lower:]' | tr ' ' '-')"
pkgname="epson-inkjet-printer-${_name}"
pkgver=1.0.2
pkgrel=1
# pkgdesc="Epson inkjet printer driver (L130, L132, L220, L222, L310, L312, L360, L362, L365, L366, L455, L456)"
pkgdesc="Epson inkjet printer driver (L380, L382)"
arch=(
  'x86_64'
)
url="https://download.ebz.epson.net/man/linux/escp.html"
license=(
  'custom:Epson End User Software License Agreement'
)
depends=(
  'epson-inkjet-printer-filter'
  'glibc'
  'libgcc'
  'libstdc++'
)
makedepends=(
  'curl'
)
provides=(
  "libEpson_${_model// /_}.so"
  "libEpson_${_model// /_}.MT.so"
)
_pkgsrc="${pkgname}-${pkgver}"
source=(
  "https://download-center.epson.com/f/module/40dafa28-1032-49f9-971a-6c7f8048c2b5/${_pkgsrc}-1.src.rpm"
)
sha256sums=('7c6ca799fdb4c3c1006b168303e009dcb4740dfb3044a0e5ada6a500071eae14')
DLAGENTS=(
  'https::/usr/bin/curl -A "Mozilla" -qgb "" -fLC - --retry 3 --retry-delay 3 -o %o %u'
)

case "${CARCH}" in
  i?86)   _bit="" ;;
  x86_64) _bit="64" ;;
  *)      _bit="DUMMY" ;;
esac

prepare() {
  cd "${srcdir}"
  bsdtar -xzf "${_pkgsrc}.tar.gz"

  cd "${_pkgsrc}"
  find "ppds" -type f -name '*.ppd' -exec \
    sed -E -e 's@(^|[[:space:]]|")/[^"]*/epson_inkjet_printer_filter@\1epson_inkjet_printer_filter@g' \
           -e 's@(^|[[:space:]]|")/[^"]*/watermark@\1/usr/share/epson-inkjet-printer-filter/watermark@g' \
           -i "{}" +
}

package() {
  cd "${srcdir}/${_pkgsrc}"
  install -dm755 \
    "${pkgdir}/usr/lib" \
    "${pkgdir}/usr/share/cups/model/${pkgname}" \
    "${pkgdir}/usr/share/doc/${pkgname}" \
    "${pkgdir}/usr/share/epson-inkjet-printer-filter/resource" \
    "${pkgdir}/usr/share/licenses/${pkgname}"

  cp -va --no-preserve=ownership "lib${_bit}"/lib*.so* -t \
    "${pkgdir}/usr/lib"
  cp -va --no-preserve=ownership "ppds"/*.ppd -t \
    "${pkgdir}/usr/share/cups/model/${pkgname}"
  cp -va --no-preserve=ownership "resource"/*.data -t \
    "${pkgdir}/usr/share/epson-inkjet-printer-filter/resource"
  cp -va --no-preserve=ownership "AUTHORS" "README" *.txt -t \
    "${pkgdir}/usr/share/doc/${pkgname}"
  cp -va --no-preserve=ownership "COPYING.EPSON" \
    "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
  if [ -d "doc" ]; then
    cp -vaT --no-preserve=ownership "doc" \
      "${pkgdir}/usr/share/doc/${pkgname}/html"
  fi

  cd "${pkgdir}/usr/lib"
  for lib in lib*.so.*; do
    ln -vsf "${lib}" "${lib%.[0-9]*.[0-9]*.[0-9]*}"
    ln -vsf "${lib}" "${lib%.[0-9]*.[0-9]*}"
  done
}
