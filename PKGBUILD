# Maintainer: Patrick Northon <northon_patrick3@yahoo.ca>

_pkgname=mbedtls
pkgname=mingw-w64-${_pkgname}
pkgver=4.3.0
pkgrel=1
pkgdesc="Portable cryptographic and SSL/TLS library, aka polarssl (mingw-w64)"
arch=('any')
url="https://tls.mbed.org"
license=('Apache-2.0')
depends=('mingw-w64-crt')
makedepends=('mingw-w64-cmake' 'ninja' 'git' 'python-jsonschema' 'python-jinja')
options=(!strip !buildflags staticlibs)
source=(
	"git+https://github.com/Mbed-TLS/mbedtls.git#tag=${_pkgname}-${pkgver}"
	'git+https://github.com/Mbed-TLS/mbedtls-framework.git'
	'git+https://github.com/Mbed-TLS/TF-PSA-Crypto.git')
sha256sums=('f84d46af5ab07ec1c360f47ffe697e07fa1fe24ff691ec0aa34c8bacffc2345d'
            'SKIP'
            'SKIP')

_srcdir="${_pkgname}"
_architectures="${MINGW_W64_ARCHS:-x86_64-w64-mingw32}"
_flags=( -Wno-dev -DCMAKE_BUILD_TYPE=Release -DCMAKE_C_FLAGS_RELEASE='-DNDEBUG' )

prepare() {
	cd "${_srcdir}"

	git submodule init
	git config 'submodule.framework.url' "$srcdir/mbedtls-framework"
	git config 'submodule.tf-psa-crypto.url' "$srcdir/TF-PSA-Crypto"
	git -c 'protocol.file.allow=always' submodule update

	cd 'tf-psa-crypto'
	git submodule init
	git config 'submodule.framework.url' "$srcdir/mbedtls-framework"
	git -c 'protocol.file.allow=always' submodule update
}

build() {
	for _arch in ${_architectures}; do
		${_arch}-cmake -S "${_srcdir}" -B "build-${_arch}" "${_flags[@]}" \
			-DENABLE_PROGRAMS=OFF \
			-DENABLE_TESTING=OFF \
			-DUSE_SHARED_MBEDTLS_LIBRARY=ON \
			-DUSE_STATIC_MBEDTLS_LIBRARY=ON
		cmake --build "build-${_arch}"
	done
}

package() {
	for _arch in ${_architectures}; do
		DESTDIR="${pkgdir}" cmake --install "build-${_arch}"
		${_arch}-strip --strip-unneeded "$pkgdir"/usr/${_arch}/bin/*.dll
		${_arch}-strip -g "$pkgdir"/usr/${_arch}/lib/*.a
	done
}
