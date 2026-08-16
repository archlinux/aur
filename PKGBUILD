# Maintainer: Robin Candau <antiz@archlinux.org>

pkgname=aps
pkgver=1.3.7
pkgrel=1
pkgdesc="A fast and powerful patterns searcher for AUR packages sources"
url="https://github.com/Antiz96/aps"
arch=('x86_64' 'aarch64')
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!lto') # aws-lc crates cause linking errors
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('6b5a84d7dda43465b4cf111f6010f0e51671b9869bc60c13442e0e66f6bf42e3')

prepare() {
	cd "${pkgname}-${pkgver}"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
	cd "${pkgname}-${pkgver}"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	export AWS_LC_SYS_NO_JITTER_ENTROPY=1
	cargo build --frozen --release --all-features

	"./target/release/${pkgname}" completion bash > "${pkgname}.bash"
	"./target/release/${pkgname}" completion zsh > "${pkgname}.zsh"
	"./target/release/${pkgname}" completion fish > "${pkgname}.fish"
	"./target/release/${pkgname}" manual > "${pkgname}.1"
}

check() {
	cd "${pkgname}-${pkgver}"
	export RUSTUP_TOOLCHAIN=stable
	cargo test --frozen --all-features
}

package() {
	cd "${pkgname}-${pkgver}"
	install -Dm 755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
	install -Dm 644 "${pkgname}.bash" "${pkgdir}/usr/share/bash-completion/completions/${pkgname}"
	install -Dm 644 "${pkgname}.zsh" "${pkgdir}/usr/share/zsh/site-functions/_${pkgname}"
	install -Dm 644 "${pkgname}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/${pkgname}.fish"
	install -Dm 644 "${pkgname}.1" "${pkgdir}/usr/share/man/man1/${pkgname}.1"
	install -Dm 644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
