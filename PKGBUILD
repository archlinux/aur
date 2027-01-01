# Maintainer: Oliver Nordbjerg <hi@notbjerg.me>
# Maintainer: Kewl <xrjy@nygb.rh.bet(rot13)>

pkgname=reth
pkgver=2.12.1
pkgrel=1
pkgdesc="A fast implementation of the Ethereum protocol in Rust"
arch=('x86_64')
url="https://github.com/paradigmxyz/reth"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++' 'llvm-libs')
makedepends=('git' 'cargo' 'clang' 'llvm')
source=("git+https://github.com/paradigmxyz/reth.git#tag=v${pkgver}")
b2sums=('d0c742518cd3f2f27749071ab52800c30df86c22d6491b9a1f9105ee3666f00a6b69c1520c5d0321d1da1ec674bd9ef4dabbdac01ed2535a84da3a276d3cce99')
options=('!lto' '!strip')

prepare() {
	cd "${srcdir}/${pkgname}"

	export RUSTUP_TOOLCHAIN=stable
	export CARGO_INCREMENTAL=0
	cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
	cd "${srcdir}/${pkgname}"

	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR="${srcdir}/target"
	export CARGO_INCREMENTAL=0
	export CARGO_NET_OFFLINE=true
	# Upstream: stamp the real build time in binaries built for users
	export VERGEN_IDEMPOTENT=0

	cargo build --bin reth --frozen --release --features jemalloc,asm-keccak
}

package() {
	cd "${srcdir}/${pkgname}"

	install -Dm755 "${srcdir}/target/release/reth" "${pkgdir}/usr/bin/reth"
	install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
	install -Dm644 LICENSE-APACHE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
