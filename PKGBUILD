# Maintainer: kleines Filmröllchen <kleines at filmroellchen dot eu>
# SPDX-FileCopyrightText: 2026 kleines Filmröllchen <kleines at filmroellchen dot eu>
# SPDX-License-Identifier: 0BSD

pkgname="cargo-leptos-bin"
pkgdesc="Build tool for the Rust framework Leptos (pre-built binary)"
pkgver=0.3.14
pkgrel=1
arch=("x86_64" "aarch64")
url="https://github.com/leptos-rs/cargo-leptos"
_ghurl="https://github.com/leptos-rs/cargo-leptos"
license=("MIT")
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}" "${pkgname%-bin}-git")
options=(!debug)

source_x86_64=("${_ghurl}/releases/download/v${pkgver}/cargo-leptos-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${_ghurl}/releases/download/v${pkgver}/cargo-leptos-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=("469f02126c31c48d281d65bd095d518e8e99ac424685a170f1b9b551e36e764c")
sha256sums_aarch64=("1a5b5e5d7bbed8c2a6734e1cf935adcdaedb2a4931e34d534376680dcd112fd3")

depends=('cargo' 'cargo-generate' 'binaryen')
optdepends=(
	'dart-sass: sass support'
)

package() {
	cd "${srcdir}/cargo-leptos-${CARCH}-unknown-linux-gnu"
	install -Dm755 "cargo-leptos" -t "${pkgdir}/usr/bin"
	install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname%-bin}"
	install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname%-bin}"
}
