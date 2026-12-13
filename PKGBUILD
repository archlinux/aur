# Maintainer: fuero <fuerob@gmail.com>
pkgname=evb
_pkgname=container-voxbox
# renovate: datasource=github-releases depName=voxpupuli/container-voxbox
pkgver=10.2.0
pkgrel=1
pkgdesc='EasyVoxBox helper script'
arch=('any')
url="https://github.com/voxpupuli/container-voxbox"
source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('fd07c713352ac0f827d18e017020bfdfd21db8c0f17be7313203eb2b26889db3')
license=('AGPL-3.0-only')
depends=('bash')

package() {
  cd "${_pkgname}-${pkgver}"
  install -Dm755 ${pkgname} -t "${pkgdir}/usr/bin"
  for _file in *.md
  do
    install -Dm644 "${_file}" "${pkgdir}/usr/share/doc/${pkgname}/$(basename ${_file})"
  done
}
