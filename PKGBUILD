# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=manubulon-snmp
pkgver=2.1.0
pkgrel=1
pkgdesc="SNMP check plugins for Nagios and Icinga"
arch=('any')
url="https://github.com/SteScho/manubulon-snmp"
license=('GPL-2.0-only')
depends=('perl' 'perl-net-snmp')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7e53709009520dd2b7e64d2731e35fa64cb90408bff039a5fec8fca961023b47')

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 plugins/*.pl -t "${pkgdir}/usr/lib/monitoring-plugins"
  install -Dm644 README.md CHANGELOG.md doc/*.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
