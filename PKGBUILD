# Maintainer: Petr Špaček <pspacek@isc.org>

pkgname=bind-git
_reponame=bind9
pkgver=9.21.29.r123.g45b743f
pkgrel=2
pkgdesc='A complete, highly portable implementation of the DNS protocol: development version'
url='https://www.isc.org/software/bind/'
license=('MPL-2.0')
arch=('x86_64')
options=('!emptydirs' 'debug')
makedepends=('cmocka' 'git' 'meson' 'ninja' 'python-sphinx')
depends=('fstrm' 'glibc' 'jemalloc' 'json-c' 'krb5' 'libcap' 'libedit'
    'libidn2' 'libmaxminddb' 'libnghttp2' 'liburcu' 'libuv' 'libxml2'
    'lmdb' 'openssl' 'protobuf-c' 'zlib')
conflicts=('bind' 'bind-tools' 'dnsutils')
provides=("bind=${pkgver}" "bind-tools=${pkgver}" "dnsutils=${pkgver}" 'dns-server')
backup=('etc/named.conf'
        'var/named/127.0.0.zone'
        'var/named/localhost.zone'
        'var/named/localhost.ip6.zone')
# Optional: makepkg clones the full repo (~400 MB). It reuses an existing
# mirror, so a shallow one (~30 MB) can be pre-seeded in $SRCDEST (default:
# this directory) before the first build. Without the explicit refspec a bare
# clone never advances main.
#   git clone --bare --single-branch --branch main --depth=1000 \
#     https://gitlab.isc.org/isc-projects/bind9.git bind9
#   git -C bind9 config remote.origin.fetch '+refs/heads/main:refs/heads/main'
source=("git+https://gitlab.isc.org/isc-projects/${_reponame}.git#branch=main"
        'tmpfiles.conf'
        'sysusers.conf'
        'named.conf'
        'named.service'
        'localhost.zone'
        'localhost.ip6.zone'
        '127.0.0.zone')
sha256sums=('SKIP'
            'f0423c4ee8495da487e07e9144bec1d25f46a0cd2dfa7cfd7a761ef15bfefc98'
            'c968019a5f040a4a8f9ed13d82d4ba597652224b42f7cff123d8125af2c5108c'
            'e503b8472a82fa6bfc8d4ec011da402750166a63c319e54c48a242c81798e83a'
            '3f0f8db0a1deae270dd166b4750be7c1041b4b44891176f35a8df7dd55d24d34'
            '0011708e516128647dd25b59b6ebc465f36e85bbe0a8fbdc3eb04b7f28c2197f'
            'c06fc270e32a843c8b6d86335a2ec607d405dfba6875de8d8a9abde39a9e2c17'
            'b88fd2b99e7d42d414b329b814b9ff3304fa0ef9c67df81bde235bbfa0f3a3b8')

pkgver() {
  cd "${srcdir}/${_reponame}"
  git describe --long --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g' | sed 's/^v//'
}

build() {
  cd "${srcdir}/${_reponame}"
  # workaround for https://gitlab.isc.org/isc-projects/bind9/-/work_items/6718
  # _FORTIFY_SOURCE needs optimization; bind9 turns the glibc warning into error
  if [[ " $CFLAGS " == *' -O0 '* ]]; then
    CFLAGS+=' -Wp,-U_FORTIFY_SOURCE'
  fi
  # auto: bind9 rejects some cmocka releases, incl. 2.0.4
  arch-meson build --wipe --auto-features auto -D{dnstap,doc,doh,geoip,gssapi,idn,jemalloc,leak-detection,line,stats-json,stats-xml,zlib}=enabled
  meson compile -C build
}

package() {
  cd "${srcdir}/${_reponame}"
  install -dm755 "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 LICENSE COPYRIGHT "$pkgdir/usr/share/licenses/$pkgname/"
  cd build
  DESTDIR="$pkgdir" meson install

  cd "$srcdir"
  install -D -m644 tmpfiles.conf "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf"
  install -D -m644 sysusers.conf "$pkgdir/usr/lib/sysusers.d/$pkgname.conf"

  install -D -m644 named.service "$pkgdir/usr/lib/systemd/system/named.service"
  install -D -m640 -o 0 -g 40 named.conf "$pkgdir/etc/named.conf"

  install -d -m770 -o 0 -g 40 "$pkgdir/var/named"
  install -m640 -o 0 -g 40 localhost.zone "$pkgdir/var/named"
  install -m640 -o 0 -g 40 localhost.ip6.zone "$pkgdir/var/named"
  install -m640 -o 0 -g 40 127.0.0.zone "$pkgdir/var/named"
}

# vim:set ts=2 sw=2 et:
