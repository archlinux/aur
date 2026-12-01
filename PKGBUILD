# Maintainer: CosmicHeron <dev cosmicheron com>

_bin='ziso'
pkgname="${_bin}_compressor_rust"
pkgdesc='A rust written ziso compressor with multipple threads support'
url='https://github.com/Danixu/ziso_compressor_rust'
license=('Apache-2.0')
pkgver='1.0.3'
pkgrel='1'
arch=('x86_64' 'aarch64')
provides=("$_bin")
depends=('glibc' 'libgcc')
makedepends=('cargo')
_src="${pkgname}-${pkgver}"
source=("${_src}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('4d15b34b5c33049f1151f92d5fc8b9d2e649d1a8c9cdcbd92878d17e07f272121ad85fc275c5d0d5951b3447860b785fa2085beaa640ff5795ac33d16dfbc614')
options=('!lto')

prepare() {
	cd "$_src" || exit
	cargo fetch --locked
}

build() {
	cd "$_src" || exit
	cargo build --frozen --release
}

package() {
	cd "${srcdir}/${_src}" || exit
	install -Dm755 -t "${pkgdir}/usr/bin" "target/release/${_bin}"
	install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" 'LICENSE'
}
