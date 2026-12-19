# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ldapscripts
pkgver=2.0.8
pkgrel=1
pkgdesc="Shell scripts to manage POSIX users, groups and machines in an LDAP directory"
arch=('any')
url="http://ldapscripts.sourceforge.net/"
license=('GPL-2.0-or-later')
depends=('openldap' 'sh' 'sharutils')
backup=('etc/ldapscripts/ldapscripts.conf'
        'etc/ldapscripts/ldapscripts.passwd')
source=("https://downloads.sourceforge.net/${pkgname}/${pkgname}-${pkgver}.tgz")
sha256sums=('7db3848501f257a10417c9bcfc0b70b76d0a8093eb993f2354925e156c3419ff')

prepare() {
  # Every script refuses to run until ICONVCHAR is set.
  sed -i 's/^#ICONVCHAR=.*/ICONVCHAR="UTF-8"/' "${pkgname}-${pkgver}/etc/ldapscripts.conf"
}

package() {
  cd "${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}" PREFIX=/usr SBINDIR=/usr/bin MANDIR=/usr/share/man \
    ETCDIR=/etc/ldapscripts LIBDIR=/usr/lib/ldapscripts install
  # The scripts hold no secrets; the bind password file does.
  chmod 755 "${pkgdir}"/usr/bin/*
  chmod 644 "${pkgdir}"/etc/ldapscripts/*
  chmod 644 "${pkgdir}/usr/lib/ldapscripts/runtime"
  chmod 600 "${pkgdir}/etc/ldapscripts/ldapscripts.passwd"
  install -Dm644 README CHANGELOG -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
