# Maintainer:  Rohit Singh
# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>
# Contributor: Andre Klitzing <andre () incubo () de>

_model="202101w"
_name="$(echo "${_model}" | tr '[:upper:]' '[:lower:]' | tr ' ' '-')"
pkgname="epson-inkjet-printer-${_model}"
pkgver=1.0.3
pkgrel=1
pkgdesc="Epson inkjet printer driver (L1210, L1250, L3200, L3210)"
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
  "https://download-center.epson.com/f/module/54142a20-70bd-4f75-b146-a3a3a0bc9eee/${_pkgsrc}-1.src.rpm"
)
sha256sums=('f34c1864a65cb638fbe591b86babb05640f5d0bf7b18e674332135d386934de1')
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
