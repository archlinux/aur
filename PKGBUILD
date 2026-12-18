# Maintainer: Petr Špaček <pspacek@isc.org>
# Contributor: Bruno Pagani <archange@archlinux.org>
# Contributor: Ondřej Surý <ondrej@sury.org>
# Contributor: Julian Brost <julian@0x4a42.net>
# Contributor: Oleander Reis <oleander@oleander.cc>
# Contributor: Otto Sabart <seberm[at]gmail[dot]com>

pkgname=knot-git
pkgver=3.7.dev.r288.7e5ed9de7
pkgrel=1
pkgdesc="High-performance authoritative-only DNS server, development build"
arch=('x86_64')
url="https://www.knot-dns.cz/"
license=('GPL-2.0-or-later')
depends=('fstrm' 'glibc' 'gnutls' 'hiredis' 'libbpf' 'libcap-ng' 'libedit'
         'libgcc' 'libidn2' 'libmaxminddb' 'libmnl' 'libnghttp2' 'libngtcp2'
         'liburcu' 'libxdp' 'lmdb' 'protobuf-c' 'systemd-libs')
makedepends=('git' 'python-sphinx')
provides=("${pkgname%-git}=${pkgver}")
conflicts=("${pkgname%-git}")
backup=('etc/knot/knot.conf')
source=("git+https://gitlab.nic.cz/knot/knot-dns.git")
sha256sums=('SKIP')
options=(debug)
_gitname='knot-dns'

prepare() {
    cd "${_gitname}"
    # https://archlinux.org/todo/change-sysusers-to-fully-locked-system-accounts/
    sed -i 's/^u /u! /' distro/common/knot.sysusers
    autoreconf -fi
}

pkgver() {
    cd "${_gitname}"
    git describe --match 'v*' --long | sed 's/^v//;s/\([^-]*-\)g/r\1/;s/-/./g'
}

build() {
    cd "${_gitname}"
    ./configure \
        --prefix=/usr \
        --sbindir=/usr/bin \
        --sysconfdir=/etc \
        --localstatedir=/var/lib \
        --libexecdir=/usr/lib/knot \
        --with-rundir=/run/knot \
        --with-storage=/var/lib/knot \
        --enable-recvmmsg \
        --enable-dnstap \
        --enable-quic \
        --enable-redis=yes \
        --enable-systemd \
        --enable-reuseport \
        --enable-fastparser \
        --disable-silent-rules
    make
}

check() {
    cd "${_gitname}"
    make check
}

package() {
    cd "${_gitname}"

    make DESTDIR="${pkgdir}" install

    # Don’t keep those empty dir, manage them with systemd-tmpfiles instead
    rmdir "${pkgdir}"/{var/{lib/{knot/,},},run/{knot/,}}

    rm "${pkgdir}"/etc/knot/example.com.zone
    mv "${pkgdir}"/etc/knot/{knot.sample.conf,knot.conf}

    install -Dm644 distro/common/knot.service -t "${pkgdir}"/usr/lib/systemd/system/
    install -Dm644 distro/common/knot.tmpfiles "${pkgdir}"/usr/lib/tmpfiles.d/${pkgname}.conf
    install -Dm644 distro/common/knot.sysusers "${pkgdir}"/usr/lib/sysusers.d/${pkgname}.conf
}
