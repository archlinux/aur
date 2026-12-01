# Maintainer: CosmicHeron <dev cosmicheron com>

_bin='ziso'
pkgname="${_bin}_compressor_rust"
pkgdesc='A rust written ziso compressor with multipple threads support'
url='https://github.com/Danixu/ziso_compressor_rust'
license=('Apache-2.0')
pkgver='1.0.2'
pkgrel='1'
arch=('x86_64' 'aarch64')
provides=("$_bin")
depends=('glibc' 'libgcc')
makedepends=('cargo')
_src="${pkgname}-${pkgver}"
source=("${_src}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('e48f0d2a0379a1c4b010fcc944cb5bc278bee24d9d371416856f2dcaba6e91b100340ee43c6f9fa3ce8801d2dba5e59ed91fac8e143b2015643900daf2d0686f')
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
