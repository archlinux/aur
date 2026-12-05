# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ape-dts-bin
_pkgname=ape-dts
pkgver=2.0.27
pkgrel=1
pkgdesc="Data migration and replication between MySQL, PostgreSQL, Redis, MongoDB, Kafka and more"
arch=('x86_64' 'aarch64')
url="https://github.com/apecloud/ape-dts"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/apecloud/ape-dts/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ape-dts-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ape-dts-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('65075245e4f153a34df4e2ba221f8e52a35b7c6ccd04b9f2f70ebb5cd5fd66d3')
sha256sums_aarch64=('f194413d93899e19c35fb421b4c3a9a5a3a79f5d98bf5b4a17541923152223a2')

package() {
  install -Dm755 dt-main "${pkgdir}/usr/bin/ape-dts"
  install -Dm644 log4rs.yaml "${pkgdir}/usr/share/${_pkgname}/log4rs.yaml"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
