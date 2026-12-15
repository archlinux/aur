# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_pkgname="dolphin-memory-engine"
pkgname="${_pkgname}-bin"
pkgver=2026.12.15
pkgrel=1
pkgdesc="A RAM search made specifically to search, monitor, and edit the Dolphin emulator's emulated memory"
arch=(
  'aarch64'
  'x86_64'
)
url="https://github.com/aldelaro5/${_pkgname}"
license=(
  'MIT'
)
depends=(
  'dolphin-emu'
  'glibc'
  'libgcc'
  'libstdc++'
  'qt6-base'
)
provides=(
  "${_pkgname}"
)
conflicts=(
  "${_pkgname}"
)
_pkgsrc="${_pkgname}-${pkgver}"
source=(
  "${_pkgsrc}.svg::${url}/raw/refs/tags/${pkgver}/Source/Resources/logo.svg"
  "${_pkgsrc}-io.github.aldelaro5.dolphin-memory-engine.appdata.xml::${url}/raw/refs/tags/${pkgver}/.github/assets/io.github.aldelaro5.dolphin-memory-engine.appdata.xml"
  "${_pkgsrc}-io.github.aldelaro5.dolphin-memory-engine.desktop::${url}/raw/refs/tags/${pkgver}/.github/assets/io.github.aldelaro5.dolphin-memory-engine.desktop"
)
source_aarch64=(
  "${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-linux-arm64-binary.tar.gz"
)
source_x86_64=(
  "${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-linux-x86_64-binary.tar.gz"
)
sha256sums=('24cef39d9bd752569dd3853c0726c71a098ef1299be63a21394cac74f27d66b8'
            'fee57fde0ab80752e896f3ed8d0b9cba2bc7008038c8c2437df5412cfdbffd7f'
            '903f6631bc8d18a5184ba465b7f6fa2a79cf2317bdb5992050d8bb2002636e14')
sha256sums_aarch64=('69bd29178cfd83a4890d048c65a534635693e2d6290c727428d584ace5b22d02')
sha256sums_x86_64=('85c3cd80ef7f457fac5a52dc455b0c5d901feb25d9bfce739c3eb3a25d627596')

prepare() {
  cd "${srcdir}"
  sed -e 's/TryExec/Exec/g' \
      -i "${_pkgsrc}-io.github.aldelaro5.dolphin-memory-engine.desktop"
}

package() {
  cd "${srcdir}"
  install -vDm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -vDm644 "README.md"   "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -vDm644 "LICENSE"     "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"

  install -vDm644 "${_pkgsrc}.svg" "${pkgdir}/usr/share/pixmaps/${_pkgname}.svg"
  install -vDm644 "${_pkgsrc}-io.github.aldelaro5.dolphin-memory-engine.appdata.xml" \
    "${pkgdir}/usr/share/metainfo/io.github.aldelaro5.dolphin-memory-engine.appdata.xml"
  install -vDm644 "${_pkgsrc}-io.github.aldelaro5.dolphin-memory-engine.desktop" \
    "${pkgdir}/usr/share/applications/io.github.aldelaro5.dolphin-memory-engine.desktop"
}
