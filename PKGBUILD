# Maintainer: fuero <fuerob@gmail.com>

pkgname=openvox-editor-services
# renovate: datasource=github-releases depName=voxpupuli/openvox-editor-services
pkgver=4.0.3
pkgrel=1
pkgdesc="Language server implementation for openvox"
arch=('any')
url="https://github.com/voxpupuli/openvox-editor-services"
license=('Apache-2.0')
depends=('bash' 'ruby' 'openvox' 'puppet-lint')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('ec5f801e99cb9c4b256a5cda3faa9e4cf1973d20e74fdd7b56187bd4af51bfe1')
provides=('puppet-editor-services')
conflicts=('puppet-editor-services')

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  mkdir -p "${pkgdir}/opt/${pkgname}"
  cp -R ./* "${pkgdir}/opt/${pkgname}"
  mkdir -p "${pkgdir}/usr/bin"
  ln -snf "/opt/${pkgname}/bin/openvox-languageserver" "${pkgdir}/usr/bin/openvox-languageserver"
  ln -snf "/opt/${pkgname}/bin/openvox-debugserver" "${pkgdir}/usr/bin/openvox-debugserver"
  ln -snf "/opt/${pkgname}/bin/openvox-languageserver" "${pkgdir}/usr/bin/puppet-languageserver"
  ln -snf "/opt/${pkgname}/bin/openvox-debugserver" "${pkgdir}/usr/bin/puppet-debugserver"
}
