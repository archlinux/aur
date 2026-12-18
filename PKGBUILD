# Maintainer: Shalygin Konstantin <k0ste@k0ste.ru>
# Contributor: Shalygin Konstantin <k0ste@k0ste.ru>

pkgname='openvpn-otp'
pkgver='1.0'
pkgrel='5'
pkgdesc='This plugin adds support for TOTP and HOTP tokens (like Google Authenticator) for OpenVPN'
arch=('any')
_uri="github.com/evgeny-gridasov/${pkgname}"
url="https://${_uri}"
license=('GPL')
depends=('openvpn')
makedepends=('openssl')
source=("${pkgname}-${pkgver}.tar.gz::https://codeload.${_uri}/tar.gz/refs/tags/v${pkgver}"
	"${url}/pull/35.patch"
	"${url}/pull/41.patch")
sha256sums=('bbc68ff0e8b6b52c9d3b8b0516f34660392d7f4f79df4cb6c5c1811da16d6899'
            'f68add4508d223ae6daec9f8ae9e1108edf6c60af0b02f8c190ca0c4cff48fa7'
            '0f7108d97b80b8aa0a9dcc02399dfad7c4a367fdef9f0fb3c887fce4d226e021')

prepare() {
  cd "${pkgname}-${pkgver}"
  for e in "${srcdir}/"*".patch"
    do
    echo "Apply patch: ${e}"
    patch -p1 -i "${e}"
  done
}

build() {
  cd "${pkgname}-${pkgver}"
  export CFLAGS="${CFLAGS} ${DEBUG_CFLAGS}"
  export CXXLAGS="${CXXFLAGS} ${DEBUG_CXXFLAGS}"
  export LDFLAGS="${LDFLAGS}"
  ./autogen.sh
  ./configure \
    --prefix="/usr" \
    --with-openvpn-plugin-dir="/usr/lib/openvpn/plugins"
  make
}

package() {
  cd "${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}" install
  libtool --finish "${pkgdir}/usr/lib/openvpn/plugins"
}
