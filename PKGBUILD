# Maintainer: Philipp Micheel <bbx0+aur at bitdevs dot de>
# Contributor: Philipp Micheel <bbx0+borgreport at bitdevs dot de>

# shellcheck shell=bash disable=SC2034,SC2154,SC2164

pkgname=borgreport
pkgver=0.4.0
pkgrel=1
pkgdesc="Monitor BorgBackup: health checks, mailed reports and metrics"
arch=('x86_64' 'aarch64')
url="https://github.com/bbx0/${pkgname}"
license=('GPL-3.0-or-later')
depends=('borg' 'glibc' 'libgcc')
makedepends=('cargo' 'grep' 'sed')
optdepends=('smtp-forwarder: send the report via sendmail')
install=borgreport.install
source=("${pkgname}-${pkgver}.tar.gz::${url}//releases/download/v${pkgver}/borgreport-${pkgver}.tar.gz")
b2sums=('d42cd1902e2a24418f3e13d00110c348d07066dae72c3abb4f47b12e2f1d7d39bc2042eb20ce96cf64d75adc3c934d526cdf47ffb933e9e99101f73ed1556a04')

prepare() {
	cd "${pkgname}-${pkgver}"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	export CARGO_REGISTRIES_CRATES_IO_PROTOCOL=sparse

	make prepare
}

build() {
	cd "${pkgname}-${pkgver}"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	export CARGO_INCREMENTAL=0

	make build
}

check() {
	cd "${pkgname}-${pkgver}"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_INCREMENTAL=0

	cargo test --frozen --all-features
}

package() {
	cd "${pkgname}-${pkgver}"
	make DESTDIR="${pkgdir}" PREFIX=/usr install
	install -Dm0644 -t "${pkgdir}/usr/share/doc/${pkgname}/" "README.md"
	install -Dm0644 -t "${pkgdir}/usr/share/licenses/${pkgname}/" "LICENSE"
	install -Dm0644 -t "${pkgdir}/usr/share/licenses/${pkgname}/" "LICENSE-THIRD-PARTY.md"
}
