# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=analog
pkgver=6.0.18
pkgrel=1
pkgdesc="Web server log file analyser (Analog CE)"
arch=('x86_64' 'aarch64')
url="https://github.com/c-amie/analog-ce"
license=('GPL-2.0-only')
depends=('glibc')
optdepends=('perl: anlgform.pl, the CGI front end for anlgform.html')
backup=('etc/analog.cfg')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('6c5d3f05643196b64eadeccb7b5063e2508c0155ac34c1fe848f6d055c371933')

prepare() {
  cd "analog-ce-${pkgver}/src"
  # Analog compiles its paths in. They go into src/Makefile rather than onto the make
  # command line, which would also override DEFS in the bundled libraries' own builds.
  local defs='-DLOGSDIR=\\"/var/log/httpd/\\" -DLOGFILE=\\"access_log\\" -DIMAGEDIR=\\"/analog/\\"'
  defs+=' -DLANGDIR=\\"/usr/share/analog/lang/\\" -DCACHEDIR=\\"/var/cache/analog/\\"'
  defs+=' -DDNSDIR=\\"/var/cache/analog/dns/\\" -DCONFIGDIR=\\"\\" -DOUTDIR=\\"\\" -DERRDIR=\\"\\"'
  defs+=' -DHEADERDIR=\\"\\" -DLOCKDIR=\\"/run/lock/\\" -DDEFAULTCONFIGFILE=\\"/etc/analog.cfg\\"'
  sed -i "s|^DEFS = .*|DEFS = ${defs}|; s|^CFLAGS = .*|CFLAGS = ${CFLAGS} ${LDFLAGS}|; s|^CC = .*|CC = ${CC:-gcc}|" Makefile
}

build() {
  cd "analog-ce-${pkgver}"
  make
}

package() {
  cd "analog-ce-${pkgver}"
  install -Dm755 analog "${pkgdir}/usr/bin/analog"
  install -Dm644 analog.cfg-sample "${pkgdir}/etc/analog.cfg"
  install -Dm644 analog.man "${pkgdir}/usr/share/man/man1/analog.1"
  install -d "${pkgdir}/usr/share/analog"
  cp -r --no-preserve=ownership images lang "${pkgdir}/usr/share/analog/"
  install -Dm755 anlgform.pl "${pkgdir}/usr/share/analog/anlgform.pl"
  install -Dm644 anlgform.html "${pkgdir}/usr/share/analog/anlgform.html"
  install -d "${pkgdir}/usr/share/doc/${pkgname}"
  cp -r --no-preserve=ownership docs examples how-to "${pkgdir}/usr/share/doc/${pkgname}/"
  install -Dm644 Licence.txt "${pkgdir}/usr/share/licenses/${pkgname}/Licence.txt"
}
