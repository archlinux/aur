# Maintainer: William Varmus <0@willvar.tw>
# Contributor: Nicholas Yim <nickyim05@gmail.com>
# Contributor: Leo <i@setuid0.dev>

_extname=event
pkgname=php-${_extname}
pkgver=4.0.2
pkgrel=1
pkgdesc='Provides interface to libevent library for PHP'
arch=('x86_64')
url="https://bitbucket.org/osmanov/pecl-${_extname}"
license=('PHP-3.01')
depends=('php>=8.1' 'libevent' 'openssl')
source=("${pkgname}-${pkgver}.tgz::https://pecl.php.net/get/${_extname}-${pkgver}.tgz")
sha256sums=('7677258f5dc324752b310cd7c3c5f64baf36b49a89708247bfe0a3d3218b0069')

prepare() {
  cd "${srcdir}/${_extname}-${pkgver}"
  phpize --clean
  phpize
  ./configure --prefix=/usr \
    --with-event-core \
    --with-event-extra \
    --with-event-openssl \
    --with-event-pthreads \
    --enable-sockets \
    --enable-event-sockets
  printf 'extension=%s.so\n' "${_extname}" > "${_extname}.ini"
}

build() {
  cd "${srcdir}/${_extname}-${pkgver}"
  # Pass Arch's linker hardening flags through the phpize-generated Makefile.
  make LDFLAGS="${LDFLAGS}"
}

check() {
  cd "${srcdir}/${_extname}-${pkgver}"
  printf 'extension=%s/sockets.so\n' "$(php-config --extension-dir)" > test.ini
  NO_INTERACTION=1 REPORT_EXIT_STATUS=1 TEST_PHP_ARGS='-q -n -c test.ini' make test
}

package() {
  cd "${srcdir}/${_extname}-${pkgver}"
  make INSTALL_ROOT="${pkgdir}" install
  install -Dm644 "${_extname}.ini" "${pkgdir}/etc/php/conf.d/${_extname}.ini" \
  && install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
