# Maintainer: Petr Špaček <pspacek@isc.org>

_basen=unbound
pkgname=${_basen}-git
pkgver=1.26.3.r123.g590098ff8
pkgrel=1
pkgdesc="Validating, recursive, and caching DNS resolver"
arch=(x86_64)
url="https://unbound.net/"
license=(BSD-3-Clause)
depends=(
  bash
  dnssec-anchors
  expat
  glibc
  hiredis
  libevent
  libnghttp2
  libngtcp2
  libsodium
  openssl
  protobuf-c
  python
  systemd-libs
)
makedepends=(git swig systemd)
options=(debug)
conflicts=(${_basen})
provides=("${_basen}=${pkgver}" libunbound.so)
backup=(etc/${_basen}/${_basen}.conf)
source=(
  "git+https://github.com/NLnetLabs/unbound.git#branch=master"
  "${_basen}-1.14.0-trust_anchor_file.patch"
  ${_basen}-sysusers.conf
  ${_basen}-tmpfiles.conf
  ${_basen}-trusted-key.hook
)
sha512sums=('SKIP'
            '9590d3d459d96f99cbc7482fae0f5318dd22a034e45cff18079e4f3c9f9c3c1d7af90cdd5353fb469eac08c535555fd164097b496286b807b2117e8a3a6cd304'
            '1f81ed1b42cf9cc0b38c8f9ccc70ab8e55c39015ed3d2d344ec86233180a84b38596941cb4686c18478400843b9ba119674a79d6add91cc0277751bfc83af88e'
            '6b1849ae9d7cf427f6fa6cd0590e8f8c3f06210d2d6795e543b0f325a9e866db0f5db2275a29fa90f688783c0dd16f19c8a49a9817d5f5444e13f8f2df3ff712'
            '613826cdf5ab6e77f2805fa2aa65272508dcd11090add1961b3df6dfac3b67db016bc9f45fbcf0ef0de82b2d602c153d5263a488027a6cf13a72680b581b266d')
b2sums=('SKIP'
        '0978ab5c0474ed29de9c0904a46d114413e094dafeadaac4f10cdbc19e4152fcc064d7cdb8c331da7c2531075aa699326b84e21da1a8218a6f00a10f0e107b3d'
        'd49be0b8338a23446604be7ea566a661ac87198894ae0327d4d4ea6ed57717ec5bd3ba5b10e0074ccef788284ed02efdeae06c7883dd2e7ba100fa910a8730ec'
        'd3951006b43068be904c6b91a9e0563d56228225854e12b40abbdd4ba9b47338e97265837297a6de879acbc8051bb749163f9457683f5e12fc29ac2e7b687fd3'
        'd28785390eb6c125bd26ca11f097fe8864b080482157deeb7c70e9bee47ff2844abaed574db59a7c152ed3ec0acba05cfee4c3751f7a9f553320b064578f86c7')

prepare() {
  cd ${_basen}
  # enable trusted-anchor-file and set it to an unbound specific location
  patch -Np1 -i ../"${_basen}-1.14.0-trust_anchor_file.patch"
  autoreconf -fiv
}

pkgver() {
  cd "${_basen}"
  git describe --long | sed -e 's/release-//' -e 's/-/.r/' -e 's/-/./'
}

build() {
  cd ${_basen}
  ./configure --prefix=/usr \
              --sysconfdir=/etc \
              --localstatedir=/var \
              --sbindir=/usr/bin \
              --disable-rpath \
              --enable-dnscrypt \
              --enable-dnstap \
              --enable-pie \
              --enable-relro-now \
              --enable-subnet \
              --enable-systemd \
              --enable-tfo-client \
              --enable-tfo-server \
              --enable-cachedb \
              --with-libhiredis \
              --with-conf-file=/etc/unbound/unbound.conf \
              --with-pidfile=/run/unbound.pid \
              --with-rootkey-file=/etc/trusted-key.key \
              --with-libevent \
              --with-libnghttp2 \
              --with-libngtcp2 \
              --with-pyunbound \
              --enable-debug
  # prevent excessive overlinking due to libtool
  sed -i -e 's/ -shared / -Wl,-O1,--as-needed\0/g' libtool
  make
}

check() {
  cd ${_basen}
  make -k check
}

package() {
  cd ${_basen}
  make DESTDIR="${pkgdir}" install
  install -vDm 644 contrib/${_basen}.service -t "${pkgdir}"/usr/lib/systemd/system/
  install -vDm 644 LICENSE -t "${pkgdir}"/usr/share/licenses/${pkgname}/
  install -vDm 644 ../${_basen}-sysusers.conf "${pkgdir}"/usr/lib/sysusers.d/${_basen}.conf
  install -vDm 644 ../${_basen}-tmpfiles.conf "${pkgdir}"/usr/lib/tmpfiles.d/${_basen}.conf
  # libalpm hook to copy the dnssec-anchors provided key to /etc/unbound
  install -vDm 644 ../${_basen}-trusted-key.hook -t "${pkgdir}"/usr/share/libalpm/hooks/
}
