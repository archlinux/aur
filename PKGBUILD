# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mod_evasive
pkgver=2.4.0
pkgrel=1
pkgdesc="Apache module that limits HTTP denial of service and brute force attempts"
arch=('x86_64' 'aarch64')
url="https://github.com/jvdmr/mod_evasive"
license=('GPL-2.0-only')
depends=('apache' 'glibc')
optdepends=('smtp-forwarder: DOSEmailNotify messages')
backup=('etc/httpd/conf/extra/mod_evasive.conf')
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('1d55dd6005c3aaa95f75c555c7d7f555992a1cf849a93fd2fd6cdfd32ac9ccac')

prepare() {
  # The module registers itself as mod_evasive24.c, so the upstream condition never matches.
  sed -i 's|<IfModule mod_evasive.c>|<IfModule evasive_module>|' "${pkgname}-${pkgver}/mod_evasive.conf"
}

build() {
  cd "${pkgname}-${pkgver}"
  apxs -Wc,"${CFLAGS} ${CPPFLAGS}" -Wl,"${LDFLAGS}" -c mod_evasive24.c
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 .libs/mod_evasive24.so "${pkgdir}/usr/lib/httpd/modules/mod_evasive24.so"
  install -Dm644 mod_evasive.conf "${pkgdir}/etc/httpd/conf/extra/mod_evasive.conf"
  install -Dm644 README.md CHANGELOG -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
