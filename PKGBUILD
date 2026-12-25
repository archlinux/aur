# Maintainer: Scott <158021536+nathawatc@users.noreply.github.com>
# shellcheck shell=bash disable=SC2034,SC2154,SC2164

pkgname=shell-mcp
pkgver=0.1.2
pkgrel=1
pkgdesc="Scoped, allowlisted shell access over the Model Context Protocol"
arch=('x86_64' 'aarch64')
url="https://github.com/devrelopers/shell-mcp"
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')

source=("${pkgname}-${pkgver}.tar.gz::https://static.crates.io/crates/${pkgname}/${pkgname}-${pkgver}.crate")
b2sums=('529c933c6da3e187774b767399515ae1f350aa5db2a318a85915e016b370d59f092444950552119977c4afd76e9b796ff7f98bc7b17bde2af7767e49ecb6a441')

prepare() {
	cd "${pkgname}-${pkgver}"

	cargo fetch --locked
}

build() {
	cd "${pkgname}-${pkgver}"

	cargo build --frozen --release --target-dir target
}

check() {
	cd "${pkgname}-${pkgver}"

	cargo test --frozen --release --target-dir target
}

package() {
	cd "${pkgname}-${pkgver}"

	install -Dm755 target/release/shell-mcp \
		"${pkgdir}/usr/bin/shell-mcp"
}
