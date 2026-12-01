# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_pkgname="gocloc"
pkgname="${_pkgname}-bin"
pkgver=0.7.1
pkgrel=1
pkgdesc="A little fast CLOC (Count Lines Of Code)"
arch=(
  'aarch64'
  'i686'
  'x86_64'
)
url="https://github.com/hhatto/${_pkgname}"
license=(
  'MIT'
)
provides=(
  "${_pkgname}"
)
conflicts=(
  "${_pkgname}"
)
source_aarch64=(
  "${_pkgname}_${pkgver}_Linux_arm64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}_Linux_arm64.tar.gz"
)
source_i686=(
  "${_pkgname}_${pkgver}_Linux_i386.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}_Linux_i386.tar.gz"
)
source_x86_64=(
  "${_pkgname}_${pkgver}_Linux_x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}_Linux_x86_64.tar.gz"
)
sha256sums_aarch64=('236d7400b4f56fc1bae47224a64bedd56ff3c3805b7ff2d45f76a7e7071217dd')
sha256sums_i686=('6de9480b68c156f0d52540f4767476bf5f9ed6622b32c63610213cbec45aafae')
sha256sums_x86_64=('b0b01bf52699ac2d3363b5f79d21e45664debb4b0c10bb9bd900f152113a85b7')

package() {
  cd "${srcdir}"
  install -vDm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -vDm644 "README.md"   "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -vDm644 "LICENSE"     "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
}
