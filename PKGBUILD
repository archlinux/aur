# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=logcheck
pkgver=1.4.7
pkgrel=1
pkgdesc="Mail reports of unusual entries in the system journal and log files"
arch=('any')
url="https://salsa.debian.org/debian/logcheck"
license=('GPL-2.0-only')
depends=('bash' 'inetutils' 'lockfile-progs' 'mime-construct' 'perl' 'run-parts' 'systemd')
makedepends=('docbook-xsl' 'libxslt')
optdepends=('smtp-forwarder: deliver the reports by mail')
backup=('etc/logcheck/header.txt'
        'etc/logcheck/logcheck.conf'
        'etc/logcheck/logcheck.logfiles'
        'etc/logcheck/logcheck.logfiles.d/journal.logfiles'
        'etc/logcheck/logcheck.logfiles.d/syslog.logfiles')
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::${url}/-/archive/debian/${pkgver}/logcheck-debian-${pkgver}.tar.gz"
        "${pkgname}.sysusers"
        "${pkgname}.tmpfiles")
sha256sums=('0e0035cc657a4fa9fda2fe4b15bae7775c52328ef771e350248c8deacfb06448'
            '247a21e61291ecdbf1beff9f3825e5a24324cfac6a91c4d702769a9e398575f0'
            'e8a58d43619d7a7ba5fa6cc036f33d01b87a908dc04db6777252081c9902fe96')

prepare() {
  cd "logcheck-debian-${pkgver}"
  sed -i '/dpkg-parsechangelog/d' Makefile
  sed -i "s/^VERSION=unknown\$/VERSION=${pkgver}/; s|/usr/sbin|/usr/bin|g" src/logcheck
  # The second ExecStart only waits for exim4, Debian's default mailer.
  sed -i '/exim4/d; /sleep 10/d; s|/usr/sbin|/usr/bin|' debian/logcheck.service
  # mime-construct lives in vendor_perl, which is not in the default service PATH.
  sed -i '/^Type=oneshot/a Environment=PATH=/usr/local/bin:/usr/bin:/usr/bin/vendor_perl' debian/logcheck.service
  # Arch logs to the journal; these files exist only with a syslog daemon.
  sed -i 's|^/var/log|#&|' etc/logcheck.logfiles.d/syslog.logfiles
}

build() {
  cd "logcheck-debian-${pkgver}"
  # Debian's docbook-to-man is not packaged here; the page is also well-formed XML.
  sed '1s/PUBLIC "[^"]*" //; s/^<!doctype/<!DOCTYPE/' docs/logcheck.sgml > logcheck.xml
  xsltproc --nonet /usr/share/xml/docbook/xsl-stylesheets-nons/manpages/docbook.xsl logcheck.xml
  sed -i 's/\[FIXME: source\]/logcheck/; s/\[FIXME: manual\]/System Administration/' logcheck.8
}

package() {
  cd "logcheck-debian-${pkgver}"
  make DESTDIR="${pkgdir}" SBINDIR=usr/bin install
  # tmpfiles.d and systemd create the state and lock directories.
  rm -r "${pkgdir:?}/run" "${pkgdir:?}/var"
  chmod 755 "${pkgdir}/etc/logcheck"
  install -m644 debian/header.txt "${pkgdir}/etc/logcheck/header.txt"
  install -Dm644 debian/logcheck.{service,timer} -t "${pkgdir}/usr/lib/systemd/system/"
  install -Dm644 "${srcdir}/logcheck.sysusers" "${pkgdir}/usr/lib/sysusers.d/logcheck.conf"
  install -Dm644 "${srcdir}/logcheck.tmpfiles" "${pkgdir}/usr/lib/tmpfiles.d/logcheck.conf"
  install -Dm644 logcheck.8 docs/logtail.8 docs/logtail2.8 -t "${pkgdir}/usr/share/man/man8/"
  install -Dm644 docs/logcheck-test.1 -t "${pkgdir}/usr/share/man/man1/"
  install -Dm644 docs/README.* -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
