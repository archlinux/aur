# Maintainer: Konstantin Shalygin <k0ste@k0ste.ru>
# Contributor: Konstantin Shalygin <k0ste@k0ste.ru>

pkgname='mstflint'
pkgver='4.38.1.1'
_pkgver='4.38.1-1'
pkgrel='1'
pkgdesc='Open source version of MFT (Mellanox Firmware Tools)'
arch=('x86_64' 'aarch64')
_uri="github.com/Mellanox/${pkgname}"
url="https://${_uri}"
license=('GPL2' 'custom:"OpenIB.org BSD"')
depends=('python' 'iniparser' 'openssl' 'libxml2' 'libidn2' 'libpsl'
	 'libunistring' 'zlib' 'xz' 'icu' 'keyutils' 'brotli' 'sqlite'
	 'libxml2' 'jsoncpp' 'curl' 'libnghttp2' 'muparser')
makedepends=('rdma-core')
source=("${pkgname}-${_pkgver}.tar.gz::https://codeload.${_uri}/tar.gz/refs/tags/v${_pkgver}")
sha256sums=('140c7b6593bb5d9c4e302523014cda6714da1a23a66e5c4ef1ba33e211096e80')

build() {
  cd "${pkgname}-${_pkgver}"
  export CFLAGS="${CFLAGS} ${DEBUG_CFLAGS}"
  export CXXLAGS="${CXXFLAGS} ${DEBUG_CXXFLAGS}"
  export LDFLAGS="${LDFLAGS}"
  autoreconf -fvi
  ./configure \
    --prefix="/usr" \
    --sbindir="/usr/bin" \
    --libexecdir="/usr/lib" \
    --sysconfdir="/etc" \
    --localstatedir="/var/${pkgname}" \
    --disable-silent-rules \
    --enable-fw-mgr \
    --enable-nvfwreset \
    --enable-adb-generic-tools \
    --enable-xml2
  make
}

check() {
  cd "${pkgname}-${_pkgver}"
  make check
}

package() {
  cd "${pkgname}-${_pkgver}"
  make DESTDIR="${pkgdir}" install
  install -Dm0644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm0644 "README" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
