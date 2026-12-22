# Maintainer: kleines Filmröllchen <kleines at filmroellchen dot eu>
# Contributor: Funami
# SPDX-FileCopyrightText: 2026 kleines Filmröllchen <kleines at filmroellchen dot eu>
# SPDX-License-Identifier: 0BSD

pkgname="wasm-pack-bin"
pkgdesc="Your favorite Rust -> Wasm workflow tool"
pkgver=0.15.2
pkgrel=1
arch=("x86_64" "aarch64")
url="https://github.com/wasm-bindgen/wasm-pack"
_ghurl="https://github.com/wasm-bindgen/wasm-pack"
license=("MIT" "Apache-2.0")
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
options=(!debug)

source_x86_64=("${_ghurl}/releases/download/v${pkgver}/wasm-pack-v${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${_ghurl}/releases/download/v${pkgver}/wasm-pack-v${pkgver}-aarch64-unknown-linux-musl.tar.gz")
b2sums_x86_64=("95c3eabd04e4518fbe4bd2414867a564cafee729f51a5b8a19bd8252cbee0cdf4bb73143ed6e5d168447f3583f8a3168915bdc90aeb032435ed2aedb14d3c35d")
b2sums_aarch64=("1456cd89da891d9a7f0ea624888b079427da978c1b0ce143b332fe910fbf0d240377d902152ac4d7a1b38ef4f60e31e4615a8648a1a0e75c71a5b01c507023b2")

optdepends=(
	'rust: for building Rust crates'
	'rustup: for building Rust crates and installing Wasm toolchains'
)

package() {
	cd "${srcdir}/wasm-pack-v${pkgver}-${CARCH}-unknown-linux-musl"
	install -Dm755 "wasm-pack" -t "${pkgdir}/usr/bin"
	install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
	install -Dm644 "LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
	install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
