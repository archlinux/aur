# Contributor: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Christian Rebischke <chris.rebischke@archlinux.org>
# Contributor: Levente Polyak <anthraxx[at]archlinux[dot]org>
# Contributor : Daniel Micay <danielmicay@gmail.com>

## GPG key: https://greenbone.net/GBCommunitySigningKey.asc

pkgname=gvm-libs
pkgver=23.22.1
pkgrel=1
pkgdesc='greenbone-vulnerability-manager libraries'
arch=('x86_64')
url="https://github.com/greenbone/gvm-libs"
license=('GPL')
groups=('greenbone-vulnerability-manager')
depends=(
	'cjson'
	'gnutls'
	'hiredis'
	'json-glib'
	'libgcrypt'
	'libgio-2.0.so'
	'libglib-2.0.so'
	'libgpgme.so'
	'libldap'
	'libnet'
    'libpcap'
	'libssh.so'
	'libuuid.so'
	'libxml2.so'
	'paho-mqtt-c'
	'radcli'
	'zlib')
makedepends=('cmake' 'doxygen' 'graphviz')
provides=(
	"libgvm_base.so=${pkgver::2}-64"
	"libgvm_boreas.so=${pkgver::2}-64"
	"libgvm_gmp.so=${pkgver::2}-64"
	"libgvm_osp.so=${pkgver::2}-64"
	"libgvm_util.so=${pkgver::2}-64")
replaces=('openvas-libraries')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "$pkgname-$pkgver.tar.gz.asc::$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz.asc"
        "0001-osp_timeout.patch")
sha512sums=('bca7d423f1638a4c111b7494e37aeee84c90599ed930706c1462fbbb741b2b6f636293ec4169c49ec379413c72f7d2fcbf5da3bc0d66882f91321e795fe43660'
            'SKIP'
            '7e695991acb8c34d987439c9e8d3b46030dce5c78b413cbf293442e4cb1df11e37a27f443cabf6c979261728828ed6d04339d8e20d4bb20826bbc1e2c94e3f3f')
validpgpkeys=('8AE4BE429B60A59B311C2E739823FAA60ED1E580') # GVM Transfer Integrity


prepare() {
	cd "$pkgname-$pkgver"
	sed -i '/-Werror/d' CMakeLists.txt
    patch -Np2 -i "${srcdir}"/0001-osp_timeout.patch
}

build() {
	cmake \
		-B build \
		-S "$pkgname-$pkgver" \
		-DCMAKE_BUILD_TYPE=None \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DLIBDIR=/usr/lib \
		-DSYSCONFDIR=/etc \
		-DLOCALSTATEDIR=/var
	make -C build
	make -C build doc
}

package() {
	make DESTDIR="${pkgdir}/" -C build install

	# Install doc (should be possible via cmake)
	install -Dm644 build/doc/generated/html/* -t "${pkgdir}/usr/share/doc/${pkgname}/html/"

	# Otherwise this package would install /run/gvm
	# Let this be created by gvmd
	rm -rf "$pkgdir/run"
}
