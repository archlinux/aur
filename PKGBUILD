# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_pkgname="vault-unseal"
pkgname="${_pkgname}-bin"
pkgver=1.0.3
pkgrel=1
pkgdesc="Auto-unseal utility for Hashicorp Vault"
arch=(
  'aarch64'
  'armv7h'
  'x86_64'
)
url="https://github.com/lrstanley/${_pkgname}"
license=(
  'MIT'
)
provides=(
  "${_pkgname}"
)
conflicts=(
  "${_pkgname}"
)
_pkgsrc="${_pkgname}-${pkgver}"
source=(
  "${_pkgsrc}-README.md::${url}/raw/refs/tags/v${pkgver}/README.md"
  "${_pkgsrc}-LICENSE::${url}/releases/download/v${pkgver}/LICENSE"
)
source_aarch64=(
  "${_pkgsrc}-aarch64::${url}/releases/download/v${pkgver}/${_pkgname}_linux_arm64"
)
source_armv7h=(
  "${_pkgsrc}-armv7h::${url}/releases/download/v${pkgver}/${_pkgname}_linux_armv6"
)
source_x86_64=(
  "${_pkgsrc}-x86_64::${url}/releases/download/v${pkgver}/${_pkgname}_linux_amd64"
)
sha256sums=('b4b63e4303bcd8ae19f6f81261ca3be9b4a292e4eb20c5dc756407841de9dea0'
            '22d93750efb7875342ea064b53b257af2ab534d304e3bf613e968edf018799eb')
sha256sums_aarch64=('ad3dfd33b372ee3ee781d6059929d752da921c6c98012a4d111b059f770ceea4')
sha256sums_armv7h=('398c04a2e95201b08e789021b6234a83c81767bf71311085f0920ba23a2742e3')
sha256sums_x86_64=('eb6f754057c94a506c82fdb179eab897352f8a6fee44a9e872954e1a1c05aca3')

package() {
  cd "${srcdir}"
  install -vDm755 "${_pkgsrc}-${CARCH}"  "${pkgdir}/usr/bin/${_pkgname}"
  install -vDm644 "${_pkgsrc}-README.md" "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -vDm644 "${_pkgsrc}-LICENSE"   "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
}
