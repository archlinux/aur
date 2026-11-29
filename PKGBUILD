# Maintainer: William Varmus <0@willvar.tw>

_extname=jsonpath
pkgname=php-$_extname
pkgdesc='Extract data using JSONPath notation for PHP'
pkgver=5.0.0
pkgrel=1
arch=('x86_64')
url='https://github.com/supermetrics-public/pecl-jsonpath'
license=('PHP-3.01')
depends=('php>=8.3')
source=("${pkgname}-${pkgver}.tgz::https://pecl.php.net/get/${_extname}-${pkgver}.tgz")
sha256sums=('17b23ad80b9196e68b4c58b6748484f72de1fe1bbb8d497850a3f99792c6bbc1')

prepare() {
  cd "${srcdir}/${_extname}-${pkgver}"
  phpize --clean
  phpize
  ./configure --prefix=/usr --enable-jsonpath
  echo "extension=${_extname}.so" > "${_extname}.ini"
}

build() {
  cd "${srcdir}/${_extname}-${pkgver}"
  make
}

check() {
  cd "${srcdir}/${_extname}-${pkgver}"
  TEST_PHP_ARGS="-q -n" make test
}

package() {
  cd "${srcdir}/${_extname}-${pkgver}"
  make INSTALL_ROOT="${pkgdir}" install
  install -Dm644 "${_extname}.ini" "${pkgdir}/etc/php/conf.d/${_extname}.ini" \
  && install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
