# Maintainer: Deon Spengler <deon at spengler dot co dot za>
# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# Contributor: DJ Lucas <dj at linuxfromscratch dot org>
# Contributor: Steven Hiscocks <steven at hiscocks dot me dot uk>
# Contributor: Andre Wayand <aur-sope at awayand dot sleepmail dot com>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=sope
pkgver=5.12.15
pkgrel=1
pkgdesc="Application server and libraries of SOGo, the groupware server"
arch=(x86_64 aarch64)
url="https://github.com/Alinto/$pkgname"
license=(LGPL-2.0-or-later)
# The client libraries of the database adaptors (GDLAdaptors-4.9) and of LDAP are linked, so they're
# needed even when SOGo uses only one of them. gnustep-base by its soname, which makepkg versions
# (libgnustep-base.so=1.32-64): every release of it has a new one, so pacman holds its upgrade back
# until this package is rebuilt, instead of leaving it without its library
depends=(
  glibc
  libgcc
  libgnustep-base.so
  libobjc
  libldap
  libxml2
  mariadb-libs
  openssl
  postgresql-libs
  zlib
)
makedepends=(gcc-objc gnustep-make)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/SOPE-$pkgver.tar.gz")
sha512sums=('26102d55cf778ac0b70f0472b8d09e7c72343cbafe93481d9c6e90ced43dc789f244ad1558fd97bbf58253aeeebcb92af0a1794c1c1a3353571f7e1c05588656')
b2sums=('6ea536a218d25ad3e940176631fc09282fd78765a911a268162f6a2d9abdc15960fdb9836121beebc08a7edbc5a575bcf302b816f2161a464388fa75343a0094')

prepare() {
  cd "$pkgname-SOPE-$pkgver" || exit
  # NGObjWeb's resources (Defaults.plist, without which sogod aborts) where NGObjWeb looks for them,
  # Libraries/Resources/NGObjWeb in the GNUstep library folders: configure installs them into
  # GNUSTEP_RESOURCES, which was that folder by default until gnustep-make 2.9.4, whose GNUstep.conf
  # sets it to /usr/share. The same change as upstream's proposal
  # upstream: backport Alinto/sope#82
  # shellcheck disable=SC2016
  sed -i 's|"SOPE_NGOBJWEB=\\${GNUSTEP_RESOURCES}/NGObjWeb"|"SOPE_NGOBJWEB=\\${GNUSTEP_LIBRARY}/Libraries/Resources/NGObjWeb"|' \
    configure
  # shellcheck disable=SC2016
  grep -qF 'SOPE_NGOBJWEB=\${GNUSTEP_LIBRARY}/Libraries/Resources/NGObjWeb' configure || exit
}

build() {
  cd "$pkgname-SOPE-$pkgver" || exit
  # Not autoconf, but a script of its own: no CFLAGS or prefix, it takes them from gnustep-make.
  # - SSL with OpenSSL, which verifies certificates against the system's trust store; with GnuTLS,
  #   SOPE would need the path of a CA bundle (--ca-bundle)
  # - the XML parser, and the adaptors for MySQL/MariaDB, PostgreSQL and LDAP are built when their
  #   libraries are found; enabled here, so a missing one fails the build instead of leaving it out
  # - not a debug build, which the script makes by default: debug=yes means -O0 (general.make) and
  #   -DDEBUG for extra log output (gnustep-make), not debug symbols, which general.make always adds
  # - not stripped, as makepkg strips and splits off the debug symbols
  ./configure --with-gnustep --disable-strip --disable-debug --with-ssl=ssl \
    --enable-xml --enable-mysql --enable-postgresql --enable-openldap
  make
}

package() {
  cd "$pkgname-SOPE-$pkgver" || exit
  make install DESTDIR="$pkgdir"
  # Where NGObjWeb looks for its resources, see prepare()
  [[ -f $pkgdir/usr/lib/GNUstep/Libraries/Resources/NGObjWeb/Defaults.plist ]] || exit
}
