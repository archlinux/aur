# Maintainer: Hao Long <aur@esd.cc>
# Co-Maintainer: Misaka13514 <Misaka13514 at gmail dot com>
# Contributor: Caltlgin Stsodaat <contact@fossdaily.xyz>

_pkgname=nuclei
pkgname="${_pkgname}-bin"
pkgver=3.12.0
pkgrel=1
pkgdesc='Fast tool for configurable targeted scanning based on templates offering massive extensibility and ease of use'
arch=('i686' 'x86_64' 'armv7h' 'aarch64')
url='https://github.com/projectdiscovery/nuclei'
license=('MIT')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
depends=('glibc')
source=("LICENSE.md::https://github.com/projectdiscovery/nuclei/raw/v${pkgver}/LICENSE.md")
source_i686=("${_pkgname}-${pkgver}-i686.zip::${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_386.zip")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.zip::${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_amd64.zip")
source_armv7h=("${_pkgname}-${pkgver}-armv7h.zip::${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_arm.zip")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.zip::${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_arm64.zip")
b2sums=('2029dad2ab2740376273b715f27e950511c8392b1e575226a922a818041dbf95f60eca51f33b3b036cf5cc5b6f8f8b0a81221e1d80ff69f4ddad8e0f8ed37ba2')
b2sums_i686=('6655c49cf98bbe3c479209ebaaa8bb70b7c951c791fc78dd577f486110de0310ddff0f499374cb62d40be05b4751c5c41c88800906433c58113f56343d19a445')
b2sums_x86_64=('54807d15ac1e98c3900dfa0c18cb261c42128509b9c9394788d544dc08b203d2684ab6079b63bc88c75992bbfadf33304d8b5d523f15b3ee0cf15bd79f2935b8')
b2sums_armv7h=('b552f71b01df3fc6f3a0e74e09bbb881ff85bd5fe52154344de65943fa9d0c0c28772b3c53c12b907f889e2287e7ef95df5925e0edc59d8dd5301515da90ffb5')
b2sums_aarch64=('8a567c9f2ce09dc67af4bd17dc27c04f3c04fc5e2f460bdd0d7d08e913534a15005f184de9cf8cdc6d574bfff82859b37844479ec5e2cdd76fb68b7ce83fa192')

package() {
  install -Dvm755 "${_pkgname}" -t "${pkgdir}/usr/bin"
  install -Dvm644 README*.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dvm644 'LICENSE.md' "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim: ts=2 sw=2 et:
