# Maintainer: Ashley Bone <ashley DOT bone AT pm DOT me>
# Orginally Packaged By: Mantas Mikulėnas <grawity@gmail.com>
pkgname=rasdaemon
pkgver=1.0.1
pkgrel=2
pkgdesc="Rasdaemon is a RAS (Reliability, Availability and Serviceability) logging tool."
arch=(i686 x86_64)
url="https://github.com/mchehab/rasdaemon"
license=('GPL-2.0-or-later')
makedepends=(meson)
depends=(libtraceevent pciutils python-sqlalchemy sqlite dmidecode)
optdepends=('mariadb-libs: if MySQL/MariaDB will be used'
            'postgresql-libs: if PostgreSQL will be used'
            'python-mysqlclient: to query MySQL/MariaDB with ras-mc-ctl'
            'python-psycopg2: to query PostgreSQL with ras-mc-ctl')
backup=("etc/logrotate.d/$pkgname"
        "etc/rsyslog.d/$pkgname.conf"
        "etc/sysconfig/$pkgname"
        "etc/syslog-ng/conf.d/$pkgname.conf")
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('5c6c0c5439e4273f16493dd8c9bda67393735a353a45faa402fc28f7f3dc5081')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    meson setup --prefix=/usr --sbindir=bin build \
          -Dcxl=disabled \
          -Dreri=disabled
    make
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    make DESTDIR="$pkgdir" install
}
