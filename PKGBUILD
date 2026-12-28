# Maintainer: Phillip Schichtel <phillip@schich.tel>
# Contributor: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgauthor=superradcompany
pkgname=microsandbox
pkgdesc="Easy, fast and local-first microVM runtime"

pkgver=0.8.7
pkgrel=2
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')

url="https://microsandbox.dev"
license=('Apache-2.0' 'GPL-2.0-only' 'LGPL-2.1-only')
provides=('msb')

makedepends=('clang' 'rust' 'rust-musl' 'git' 'bc' 'python-pyelftools')
depends=('glibc' 'libgcc' 'bzip2')

options=('!strip' '!lto')

source=("git+https://github.com/${pkgauthor}/${pkgname}.git#tag=${_gitversion}")


validpgpkeys=(
    "5F8E2A8C903AB62041D285BE078F0DD2B33ABDCC" # https://github.com/toksdotdev.gpg
)

prepare() {
	cd "${pkgname}"

	git submodule update --init --recursive vendor/libkrunfw
}

build() {
	cd "${pkgname}"

	# Guest agent: static musl binary that msb embeds and runs as PID 1 inside the VM
	local _musl="${CARCH}-unknown-linux-musl"
	cargo build --release --locked --target "${_musl}" --manifest-path crates/agentd/Cargo.toml
	mkdir -p build
	cp -p "target/${_musl}/release/agentd" build/agentd

	# Guest kernel bundled as a shared library, loaded by msb at runtime
	make -C vendor/libkrunfw

	# makepkg sets SOURCE_DATE_EPOCH to the current time, which makes cargo rebuild all
	# crates with C code on every run
	SOURCE_DATE_EPOCH="$(git log -1 --format=%ct)" \
	RUSTFLAGS="--remap-path-prefix=$(pwd)=/build/" \
    cargo build --release --locked --no-default-features --features embed-binaries,net,ssh,keyring -p microsandbox-cli

	mkdir -p "./completions"

	"./target/release/msb" completion zsh > "./completions/msb.zsh"
	"./target/release/msb" completion bash > "./completions/msb.bash"
	"./target/release/msb" completion fish > "./completions/msb.fish"
}

package() {
	cd "${pkgname}"

	install -dm755 "${pkgdir}"/usr/{bin,lib}

	install -Dm755 "target/release/msb" "${pkgdir}/usr/lib/${pkgname}/msb"
	ln -sf ../lib/${pkgname}/msb "${pkgdir}/usr/bin/msb"

	# msb looks for the fully versioned libkrunfw next to its own binary
	install -Dm755 -t "${pkgdir}/usr/lib/${pkgname}" vendor/libkrunfw/libkrunfw.so.*

	install -Dm644 "completions/msb.zsh" "${pkgdir}/usr/share/zsh/site-functions/_msb"
	install -Dm644 "completions/msb.bash" "${pkgdir}/usr/share/bash-completion/completions/msb"
	install -Dm644 "completions/msb.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/msb.fish"
}
sha256sums=('51efb90ea0a3218e4035c86129d749a219a6f0f1fe87d9b562fe0db3eace4e0b')
