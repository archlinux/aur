# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

pkgname="epson-pc-fax"
pkgver=1.1.3
pkgrel=1
pkgdesc="Epson PC-FAX driver used with CUPS"
arch=(
  # 'i686'
  'x86_64'
)
url="https://download.ebz.epson.net/man/linux/pc-fax_e.html"
license=(
  # 'custom:Epson End User Software License Agreement' # precompiled .a archives
  'LGPL-2.1-or-later' # CUPS driver
  'MIT' # .ppd file
)
depends=(
  'cups'
  'ghostscript'
  'glibc'
  # 'icu55'
  'libcups'
  'libgcc'
  'libstdc++'
  'opencflite'
  # 'util-linux-libs'
)
makedepends=(
  'curl'
)
_pkgsrc="${pkgname}-${pkgver}"
source=(
  "https://download-center.epson.com/f/module/f2ed983a-ee7c-416a-a92b-b33019a993c3/${pkgname}-${pkgver}-1.src.rpm"
  "${pkgname}_system_shared_libraries.patch"
)
sha256sums=('4e6da07ef9f247220c72e9adbb6f19c0bd4a7277759e5e016225b744aaeb4ad7'
            '93b1a9cc223d941bbaa50651b17181bb6ac586bbaf96cf66bd1ba793a8779ad2')
DLAGENTS=(
  'https::/usr/bin/curl -A "Mozilla" -qgb "" -fLC - --retry 3 --retry-delay 3 -o %o %u'
)

prepare() {
  cd "${srcdir}"
  bsdtar -xzf "${_pkgsrc}.tar.gz"

  cd "${_pkgsrc}"
  patch -Np1 -i "${srcdir}/${pkgname}_system_shared_libraries.patch"

  find "ppd" -type f -name '*.ppd' -exec \
    sed -i "s|/opt/${pkgname}/cups/lib/filter/pcfax_filter|pcfax_filter|g" "{}" +
}

build() {
  export CFLAGS+=" -Wno-error=implicit-function-declaration \
                   -Wno-error=incompatible-pointer-types \
                   -Wno-error=return-mismatch"
  # export LDFLAGS+=" -no-pie"
  local configure_options=(
    --prefix='/usr'
    # --prefix="/opt/${pkgname}"
  )

  cd "${srcdir}/${_pkgsrc}"
  libtoolize
  autoreconf -vfi
  ./configure "${configure_options[@]}"
  make
}

package() {
  cd "${srcdir}/${_pkgsrc}"
  make DESTDIR="${pkgdir}" install

  install -vDm644 "AUTHORS"       "${pkgdir}/usr/share/doc/${pkgname}/AUTHORS"
  # install -vDm644 "ChangeLog"     "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG"
  install -vDm644 "NEWS"          "${pkgdir}/usr/share/doc/${pkgname}/NEWS"
  install -vDm644 "README"        "${pkgdir}/usr/share/doc/${pkgname}/README"
  # install -vDm644 "APPLE_LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/COPYING.APPLE"
  # install -vDm644 "COPYING.EPSON" "${pkgdir}/usr/share/licenses/${pkgname}/COPYING.EPSON"
  install -vDm644 "COPYING.LIB"   "${pkgdir}/usr/share/licenses/${pkgname}/COPYING.LIB"

  find "ppd" -type f -name '*.ppd' -execdir \
    install -vDm644 "{}" "${pkgdir}/usr/share/cups/model/${pkgname}/{}" \;

  cd "${pkgdir}/usr/lib"
  install -vDm755 "epfax" "${pkgdir}/usr/bin/epfax"

  find . -maxdepth 1 -type f,l -delete
}
