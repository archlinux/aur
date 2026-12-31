# Maintainer: Jose Cardoso <archlinux.org@josecardoso.com>
# Contributor: Enmanuel Moreira <enmanuelmoreira@gmail.com>

_pkggit=terramate

pkgname=terramate-bin
pkgver=0.17.4
pkgrel=2
pkgdesc="Terramate is a tool for managing multiple Terraform stacks that comes with support for change detection and code generation."
arch=('aarch64' 'i686' 'x86_64')
url="https://github.com/terramate-io/terramate"
conflicts=('terramate')
provides=('terramate')
license=('MPL-2')
source=(
  "https://github.com/terramate-io/${_pkggit}/archive/refs/tags/v${pkgver}.tar.gz"
)
source_aarch64=(
  "https://github.com/terramate-io/${_pkggit}/releases/download/v${pkgver}/${_pkggit}_${pkgver}_linux_arm64.tar.gz"
)
source_i686=(
  "https://github.com/terramate-io/${_pkggit}/releases/download/v${pkgver}/${_pkggit}_${pkgver}_linux_i386.tar.gz"
)
source_x86_64=(
  "https://github.com/terramate-io/${_pkggit}/releases/download/v${pkgver}/${_pkggit}_${pkgver}_linux_x86_64.tar.gz"
)
sha256sums=(
  '3f95c5d24efd57c6af8935ecf22461b17f1a8c9867bfc1269cd8849e19910cfc'
)
sha256sums_aarch64=(
  'a63930f2691dc3ef970fe97bc5f79ddfcb62daa38c68ca4f6bb994364a30e046'
)
sha256sums_i686=(
  '863e39032ba5b0458c07d3d88be121277b6802b8e09f262247194c07a49b6701'
)
sha256sums_x86_64=(
  '4bd2bcaebf2e6366fa68cb8f89108ed6d2d67ce2b6ff944236cc94e67e12f2a2'
)

depends=()
makedepends=()

package() {
  cd "${srcdir}"
  install -Dm755 ${_pkggit} ${pkgdir}/usr/bin/${_pkggit}
  install -Dm755 ${_pkggit}-ls ${pkgdir}/usr/bin/${_pkggit}-ls
  install -Dm644 "${srcdir}/${_pkggit}-${pkgver}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "${srcdir}/${_pkggit}-${pkgver}/LICENSE" "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
}
