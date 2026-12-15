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

makedepends=('clang' 'rust' 'rust-musl')
depends=()

options=('!strip' '!lto')

source=("git+https://github.com/superradcompany/microsandbox.git#commit=051eb600cca8c47147264ee5cb90a490ec14b395")
sha256sums=('2e7ae9440473bfbf6075a3c286f1f05900c233f52501a81e01ade735820458cd')

prepare() {
	cd "microsandbox"
	git submodule update --init --recursive vendor/libkrunfw
}


build() {
	cd "microsandbox"

	# Guest agent: static musl binary that msb embeds and runs as PID 1 inside the VM
	local _musl="${CARCH}-unknown-linux-musl"
	cargo build --release --locked --target "${_musl}" --manifest-path crates/agentd/Cargo.toml
	mkdir -p build
	cp "target/${_musl}/release/agentd" build/agentd

	RUSTFLAGS="--remap-path-prefix=$(pwd)=/build/" \
    cargo build --release --no-default-features --features embed-binaries,net,ssh,keyring -p microsandbox-cli

	mkdir -p "./completions"

	"./target/release/msb" completion zsh > "./completions/msb.zsh"
	"./target/release/msb" completion bash > "./completions/msb.bash"
	"./target/release/msb" completion fish > "./completions/msb.fish"
}

package() {
	cd "microsandbox"

	install -dm755 "${pkgdir}"/usr/{bin,lib}

	install -Dm755 "target/release/msb" "${pkgdir}/usr/lib/${pkgname}/msb"
	ln -sf ../lib/${pkgname}/msb "${pkgdir}/usr/bin/msb"

	install -Dm644 "completions/msb.zsh" "${pkgdir}/usr/share/zsh/site-functions/_msb"
	install -Dm644 "completions/msb.bash" "${pkgdir}/usr/share/bash-completion/completions/msb"
	install -Dm644 "completions/msb.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/msb.fish"
}
