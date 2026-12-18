# Maintainer: Petr Spacek <pspacek at isc dot org>

pkgname=dnsperf-git
pkgver=2.16.0.r6.c9d5b4c
pkgrel=1
pkgdesc="Tools that measure performance of authoritative Domain Name services"
arch=('x86_64')
url="https://www.dns-oarc.net/tools/dnsperf"
license=('Apache-2.0')
provides=("${pkgname%-git}=${pkgver}")
conflicts=("${pkgname%-git}")
depends=('bash' 'glibc' 'json-c' 'ldns' 'libnghttp2' 'openssl')
makedepends=('git' 'libck')
source=("git+https://codeberg.org/DNS-OARC/dnsperf.git")
sha512sums=('SKIP')

pkgver() {
  cd "${srcdir}/dnsperf"
  # v2.16.0 and later are lightweight tags
  git describe --tags --match 'v*' --long | sed 's/^v//;s/\([^-]*-\)g/r\1/;s/-/./g'
}

build() {
  cd "${srcdir}/dnsperf"
  ./autogen.sh
  ./configure --prefix=/usr --mandir=/usr/share/man
  make
}

package() {
  cd "${srcdir}/dnsperf"
  make DESTDIR="${pkgdir}" install
}
