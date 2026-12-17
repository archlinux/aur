# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_pkgname="twad"
pkgname="${_pkgname}-bin"
pkgver=0.41.0
pkgrel=1
pkgdesc="Manage DOOM engines and mods with the terminal wad launcher"
arch=(
  'x86_64'
)
url="https://github.com/zmnpl/${_pkgname}"
license=(
  'MIT'
)
provides=(
  "${_pkgname}"
)
conflicts=(
  "${_pkgname}"
)
_pkgsrc="${url##*/}-${pkgver}"
source=(
  "${_pkgsrc}-README.md::${url}/raw/refs/tags/v${pkgver}/README.md"
  "${_pkgsrc}-LICENSE::${url}/raw/refs/tags/v${pkgver}/LICENSE"
)
source_x86_64=(
  "${_pkgname}-${pkgver}-linux_v${pkgver}.zip::${url}/releases/download/v${pkgver}/${_pkgname}-linux_v${pkgver}.zip"
)
sha256sums=('941186484102f9f2fc280b652e83e39af6ada376e7b2e95591be4eec3373971a'
            '9894c7a8db2482af976d25348ef173529a16ae8cf210bd7689601fc578657f33')
sha256sums_x86_64=('d337af025efc8857eda26eff2311c65fea42848b1f986d67f0e7035a13a3fcae')

package() {
  cd "${srcdir}"
  install -vDm755 "${_pkgname}"          "${pkgdir}/usr/bin/${_pkgname}"
  install -vDm644 "${_pkgsrc}-README.md" "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -vDm644 "${_pkgsrc}-LICENSE"   "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
}
