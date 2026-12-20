# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hipercontracer
pkgver=2.2.13
pkgrel=1
pkgdesc="Ping and traceroute measurement framework for continuous connectivity tracing"
arch=('x86_64' 'aarch64')
url="https://www.nntb.no/~dreibh/hipercontracer/"
license=('GPL-3.0-or-later')
depends=('bash' 'boost-libs' 'bzip2' 'gcc-libs' 'glibc' 'hicolor-icon-theme' 'iproute2'
         'libcap' 'libpqxx' 'mariadb-libs' 'mongo-c-driver' 'openssl' 'xz' 'zlib' 'zstd')
makedepends=('boost' 'cmake' 'ghostscript' 'graphicsmagick' 'pdf2svg')
optdepends=('mariadb-clients: connect to MariaDB with dbshell'
            'openssh: synchronise results and manage nodes'
            'postgresql: connect to PostgreSQL with dbshell'
            'r: run the example result scripts'
            'rsync: synchronise results with hpct-sync')
backup=('etc/hipercontracer/hipercontracer-12345678.conf'
        'etc/hipercontracer/hpct-importer.conf'
        'etc/hipercontracer/hpct-sync.conf'
        'etc/hipercontracer/hpct-trigger-87654321.conf'
        'etc/hipercontracer/udp-echo-server.conf')
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/dreibh/hipercontracer/archive/refs/tags/hipercontracer-${pkgver}.tar.gz"
        "${pkgname}.sysusers"
        "${pkgname}.tmpfiles")
sha256sums=('2861cf33c04e8f79812e3db6da430d9547de9c27f73313cb313853305015d857'
            '622299d96d3609fb824e2c447a49f0fc2dc8f8917f9df831e9d78fd78c41304e'
            '816f448d58059f666ffde118ee6eaafee4fdfcfc4622203c6c91fadcc531a99d')

build() {
  cmake -B build -S "${pkgname}-${pkgname}-${pkgver}" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_SYSCONFDIR=/etc \
    -DCMAKE_INSTALL_LIBDIR=lib
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  install -Dm644 "${pkgname}.sysusers" "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
  install -Dm644 "${pkgname}.tmpfiles" "${pkgdir}/usr/lib/tmpfiles.d/${pkgname}.conf"
  install -Dm644 "${pkgname}-${pkgname}-${pkgver}/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
