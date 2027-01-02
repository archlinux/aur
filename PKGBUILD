# Maintainer: William Varmus <0@willvar.tw>

pkgname=proxysql-bin
pkgver=3.1.14
pkgrel=1
pkgdesc='High-performance MySQL proxy with query routing, caching, and load balancing'
arch=('x86_64')
url="https://proxysql.com/"
license=('GPL-3.0-only')
options=('!strip' '!debug')
depends=('gnutls' 'openssl' 'util-linux-libs')
optdepends=('perl: for Galera cluster tools')
provides=('proxysql')
conflicts=('proxysql')
backup=('etc/proxysql.cnf')
install="${pkgname}.install"
source=("proxysql_${pkgver}-ubuntu24_amd64.deb::https://github.com/sysown/proxysql/releases/download/v${pkgver}/proxysql_${pkgver}-ubuntu24_amd64.deb"
        "${pkgname}.sysusers"
        "${pkgname}.tmpfiles")
sha256sums=('524115c7cd8cea11a726f11b6d00147b130251f95c5f77758af8c5e0d906583a'
            'b02df38d60e58d221a8143c6cc67046d2f23aa8fad2ccd8634629065e6ca3eb8'
            '4ae70c531574127046694bf1c9d6e66509d9d270cb5dd16e8c4d5f3eabd959cc')

prepare() {
  cd "${srcdir}"
  # Extract DEB contents
  bsdtar -xf "proxysql_${pkgver}-ubuntu24_amd64.deb"
  mkdir -p extracted
  bsdtar -xf data.tar.* -C extracted
}

package() {
  cd "${srcdir}/extracted"

  # Install binary
  install -Dm755 usr/bin/proxysql "${pkgdir}/usr/bin/proxysql"

  # Install systemd services
  install -Dm644 lib/systemd/system/proxysql.service "${pkgdir}/usr/lib/systemd/system/proxysql.service"
  install -Dm644 lib/systemd/system/proxysql-initial.service "${pkgdir}/usr/lib/systemd/system/proxysql-initial.service"

  # Install sysusers and tmpfiles
  install -Dm644 "${srcdir}/${pkgname}.sysusers" "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
  install -Dm644 "${srcdir}/${pkgname}.tmpfiles" "${pkgdir}/usr/lib/tmpfiles.d/${pkgname}.conf"

  # Install configuration
  install -Dm644 etc/proxysql.cnf "${pkgdir}/etc/proxysql.cnf"

  # Install logrotate config
  install -Dm644 etc/logrotate.d/proxysql "${pkgdir}/etc/logrotate.d/proxysql"

  # Install tools and documentation
  install -Dm755 usr/share/proxysql/tools/proxysql_galera_checker.sh "${pkgdir}/usr/share/proxysql/tools/proxysql_galera_checker.sh"
  install -Dm755 usr/share/proxysql/tools/proxysql_galera_writer.pl "${pkgdir}/usr/share/proxysql/tools/proxysql_galera_writer.pl"

  # Install documentation
  install -Dm644 usr/share/doc/proxysql/README.Debian "${pkgdir}/usr/share/doc/${pkgname}/README.Debian"
  install -Dm644 usr/share/doc/proxysql/copyright "${pkgdir}/usr/share/licenses/${pkgname}/copyright"
}
