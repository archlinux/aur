# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_Name="Lerc"
_pkgname="${_Name,,}"
pkgname="${_pkgname}-bin"
pkgver=4.3.1
pkgrel=1
pkgdesc="Limited Error Raster Compression library"
arch=(
  'x86_64'
)
url="https://github.com/Esri/${_pkgname}"
license=(
  'Apache-2.0'
)
depends=(
  'glibc'
  'libgcc'
  'libstdc++'
)
makedepends=(
  'patchelf'
)
provides=(
  "${_pkgname}"
  "lib${_Name}.so"
)
conflicts=(
  "${_pkgname}"
)
_pkgsrc="${url##*/}-${pkgver}"
source=(
  "${url}/archive/refs/tags/v${pkgver}/${_pkgsrc}.tar.gz"
  "${_pkgsrc}-all.zip::${url}/releases/download/v${pkgver}/bin.zip"
)
sha256sums=('38daedd29f8ad4648fe7176a5a0a846b6b9472d26ada08c626dde899cece0806'
            '0955bcfbc37b3c723115ca40af1ce154795f2873d5fcb476d4d6c59a8eda4422')

prepare() {
  cd "${srcdir}"
  find "bin/linux" -type f -name 'lib*.so*' -exec \
      patchelf --remove-rpath "{}" \;

  cd "${_pkgsrc}"
  cp -v "${_Name}.pc.in" "${_Name}.pc"
  sed -e "s|@CMAKE_INSTALL_PREFIX@|/usr|g" \
      -e "s|@LERC_PC_INCLUDEDIR@|\${prefix}/include|g" \
      -e "s|@LERC_PC_LIBDIR@|\${prefix}/lib|g" \
      -e "s|@PROJECT_NAME@|${_Name}|g" \
      -e "s|@PROJECT_DESCRIPTION@|${pkgdesc% library}|g" \
      -e "s|@PROJECT_HOMEPAGE_URL@|${url}|g" \
      -e "s|@PROJECT_VERSION@|${pkgver}|g" \
      -i "${_Name}.pc"
}

package() {
  cd "${srcdir}"
  find "bin/linux" -type f -name 'lib*.so*' -execdir \
    install -vDm644 "{}" "${pkgdir}/usr/lib/{}" \;

  cd "${_pkgsrc}"
  install -vDm644 "${_Name}.pc" -t "${pkgdir}/usr/lib/pkgconfig"
  install -vDm644 "NOTICE" "README.md" -t "${pkgdir}/usr/share/doc/${_pkgname}/NOTICE"
  install -vDm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${_pkgname}"

  cd "src/LercLib"
  cp -va --no-preserve=ownership "include" -t "${pkgdir}/usr"

  cd "${pkgdir}/usr/lib"
  for lib in lib*.so.*; do
    ln -vsf "${lib}" "${lib%.[0-9]*}"
  done
}
