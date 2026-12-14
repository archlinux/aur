# Maintainer: Phillip Schichtel <phillip@schich.tel>
# Contributor: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgname=microsandbox
pkgdesc="Easy, fast and local-first microVM runtime"

pkgver=0.8.5
pkgrel=1

arch=('x86_64' 'aarch64')

url="https://microsandbox.dev"
license=('Apache-2.0')
provides=(msb)

makedepends=('clang' 'cargo')
depends=()

options=('!strip' '!lto')

source=("git+https://github.com/superradcompany/microsandbox.git#commit=051eb600cca8c47147264ee5cb90a490ec14b395")
sha256sums=('2e7ae9440473bfbf6075a3c286f1f05900c233f52501a81e01ade735820458cd')


build() {
	cd "microsandbox"

	RUSTFLAGS="--remap-path-prefix=$(pwd)=/build/" \
    cargo build --release --no-default-features --features embed-binaries,net,ssh,keyring -p microsandbox-cli

	mkdir -p "./completions"

	"./target/release/${_pkgname}" completion zsh > "./completions/${_pkgexec}.zsh"
	"./target/release/${_pkgname}" completion bash > "./completions/${_pkgexec}.bash"
	"./target/release/${_pkgname}" completion fish > "./completions/${_pkgexec}.fish"
}

package() {
	cd "microsandbox"

	install -dm755 "${pkgdir}"/usr/{bin,lib}

	install -Dm755 "target/release/${_pkgname}" "${pkgdir}/usr/lib/${_pkgname}/${_pkgexec}"
	ln -sf ../lib/${_pkgname}/${_pkgexec} "${pkgdir}/usr/bin/${_pkgexec}"

	install -Dm644 "completions/${_pkgexec}.zsh" "${pkgdir}/usr/share/zsh/site-functions/_${_pkgexec}"
	install -Dm644 "completions/${_pkgexec}.bash" "${pkgdir}/usr/share/bash-completion/completions/${_pkgexec}"
	install -Dm644 "completions/${_pkgexec}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/${_pkgexec}.fish"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "../LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
